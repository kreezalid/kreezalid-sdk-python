from __future__ import annotations

import json
import threading
import time
from collections.abc import Callable
from dataclasses import dataclass

from .errors import AuthenticationError
from .operation import Call, RequestOptions
from .tokens import TokenStore
from .transport import Transport


@dataclass(frozen=True)
class Credentials:
    """What a sign-in gives: the access token, and the token that renews it."""

    token: str
    refresh_token: str | None
    """None where the marketplace gives a 30-day access token alone."""
    expires_at: int | None
    """When the access token expires, in seconds since the epoch; None when unknown."""


class FrontSession:
    """The Front API session of one member.

    The access token goes with each call that accepts it; the pair is kept after
    `auth.login()` (and after an `auth.refresh()` the application makes itself) and
    dropped after `auth.logout()`. A refused access token is renewed once with
    `POST /auth/refresh`, and the call sent again; when the renewal is refused too, the
    session ends.
    """

    def __init__(
        self,
        transport: Transport,
        store: TokenStore,
        on_session_expired: Callable[[AuthenticationError], None] | None = None,
    ) -> None:
        self._transport = transport
        self._store = store
        self._on_session_expired = on_session_expired
        # Threads refused with the same token wait for one renewal, rather than spending
        # the refresh token several times.
        self._renewal = threading.Lock()
        # The token whose refusal ended the session, so that the calls refused with it
        # together end it once.
        self._expired: str | None = None

    def call(self, call: Call, options: RequestOptions | None = None) -> object:
        held = None if call.auth == "none" else self._read()
        try:
            body = self._send(call, held.token if held is not None else None, options)
        except AuthenticationError as error:
            if error.code != "invalid_token" or held is None:
                raise
            if call.operation == "logout":
                # The session was already over: signing out has nothing left to do.
                self._store.clear()
                return None
            renewed = self._renew_once(held)
            if renewed is None:
                self._expire(held.token, error)
                raise
            try:
                body = self._send(call, renewed.token, options)
            except AuthenticationError as retry_error:
                if retry_error.code == "invalid_token":
                    self._expire(renewed.token, retry_error)
                raise
        self._after(call, body)
        return body

    def expires_at(self) -> int | None:
        held = self._read()
        return held.expires_at if held is not None else None

    def renew(self) -> bool:
        """Renews the pair now. True when renewed; False when there is nothing to renew, or
        when the API refused the refresh token, which ends the session. A network failure
        is raised and leaves the session as it was."""
        held = self._read()
        if held is None or held.refresh_token is None:
            return False
        if self._renew_once(held) is None:
            self._expire(
                held.token,
                AuthenticationError(status=401, code="invalid_token", message="The refresh token was refused: sign in again."),
            )
            return False
        return True

    def _send(self, call: Call, token: str | None, options: RequestOptions | None) -> object:
        headers = {} if token is None else {"Authorization": f"Bearer {token}"}
        response = self._transport.send(
            call.method, call.path, query=call.query, body=call.body, headers=headers, options=options
        )
        return response.body

    def _after(self, call: Call, body: object) -> None:
        if call.operation in ("login", "refreshToken"):
            credentials = credentials_of(body)
            if credentials is not None:
                self._store.set(serialize(credentials))
        elif call.operation == "logout":
            self._store.clear()

    def _read(self) -> Credentials | None:
        return parse(self._store.get())

    def _renew_once(self, refused: Credentials) -> Credentials | None:
        with self._renewal:
            # Another thread may have renewed it while this one waited.
            current = self._read()
            if current is not None and current.token != refused.token:
                return current
            if refused.refresh_token is None:
                return None
            try:
                response = self._transport.send("POST", "/auth/refresh", body={"refresh_token": refused.refresh_token})
            except AuthenticationError:
                # A refused refresh token ends the session; a network failure does not.
                return None
            renewed = credentials_of(response.body)
            if renewed is not None:
                self._store.set(serialize(renewed))
            return renewed

    def _expire(self, refused: str, error: AuthenticationError) -> None:
        if self._expired == refused:
            return
        self._expired = refused
        current = self._read()
        # A sign-in that happened meanwhile started a new session: leave it alone.
        if current is not None and current.token != refused:
            return
        self._store.clear()
        if self._on_session_expired is not None:
            self._on_session_expired(error)


def credentials_of(body: object) -> Credentials | None:
    """The pair in the body of `POST /auth/login` or `POST /auth/refresh`."""
    if not isinstance(body, dict):
        return None
    token = body.get("token")
    if not isinstance(token, str) or token == "":
        return None
    refresh = body.get("refresh_token")
    return Credentials(
        token=token,
        refresh_token=refresh if isinstance(refresh, str) and refresh != "" else None,
        expires_at=_expiry_of(body),
    )


def _expiry_of(body: dict[object, object]) -> int | None:
    """`expires_at` as kept in a store, or `expires_in` counted from now as the API sends it."""
    expires_at = body.get("expires_at")
    if isinstance(expires_at, int) and not isinstance(expires_at, bool):
        return expires_at
    expires_in = body.get("expires_in")
    if isinstance(expires_in, int) and not isinstance(expires_in, bool):
        return int(time.time()) + expires_in
    return None


def parse(value: str | None) -> Credentials | None:
    """What a store holds: the pair as JSON. A value that is not JSON is an access token
    alone, as a store filled before renewal, or by the application itself, holds it."""
    if value is None or value == "":
        return None
    if value.startswith("{"):
        try:
            read = json.loads(value)
        except ValueError:
            return None
        return credentials_of(read)
    return Credentials(token=value, refresh_token=None, expires_at=None)


def serialize(credentials: Credentials) -> str:
    if credentials.refresh_token is None:
        return credentials.token
    pair: dict[str, object] = {"token": credentials.token, "refresh_token": credentials.refresh_token}
    if credentials.expires_at is not None:
        pair["expires_at"] = credentials.expires_at
    return json.dumps(pair, separators=(",", ":"))
