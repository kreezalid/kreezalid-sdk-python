from __future__ import annotations

import base64
import re
from collections.abc import Callable, Mapping
from types import TracebackType
from typing import Any

import httpx

from ..generated.admin import api as admin_api
from ..generated.front import api as front_api
from ..generated.partners import api as partners_api
from .errors import AuthenticationError
from .operation import Call, HttpMethod, OperationAuth, RequestOptions
from .session import FrontSession
from .tokens import MemoryTokenStore, TokenStore
from .transport import Connection, Transport

_DEFAULT_TIMEOUT = 30.0


def api_address(base_url: str, base_path: str) -> str:
    """The address of one API on a marketplace: its own address, or its custom domain,
    followed by the API's base path. An address that already ends with it is kept."""
    base = base_url.strip().rstrip("/")
    if not re.match(r"^https?://[^/]+", base, re.IGNORECASE):
        raise ValueError(f'base_url must be an http or https address, such as https://acme.mykreezalid.com; got "{base_url}".')
    return base if base.endswith(base_path) else f"{base}{base_path}"


class _Pool:
    """The connection pool of a client, closed with it unless the application lent it."""

    def __init__(self, http_client: httpx.Client | None) -> None:
        self.owned = http_client is None
        # Redirects are not followed: a marketplace answers on its own address, and a
        # redirect would carry the credentials elsewhere.
        self.client = http_client if http_client is not None else httpx.Client(follow_redirects=False)

    def close(self) -> None:
        if self.owned:
            self.client.close()


class _Closable:
    _pool: _Pool

    def close(self) -> None:
        """Closes the connection pool, unless it was passed as `http_client`."""
        self._pool.close()

    def __enter__(self) -> Any:
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        self.close()


class FrontClient(front_api.FrontApi, _Closable):
    """The Front API, for one member at a time: a buyer or a seller of the marketplace."""

    def __init__(
        self,
        base_url: str,
        *,
        token_store: TokenStore | None = None,
        on_session_expired: Callable[[AuthenticationError], None] | None = None,
        storefront_key: str | None = None,
        server_secret: str | None = None,
        visitor_ip: str | None = None,
        max_retries: int = 2,
        max_retry_wait: float = 60.0,
        timeout: float | None = _DEFAULT_TIMEOUT,
        headers: Mapping[str, str] | None = None,
        http_client: httpx.Client | None = None,
    ) -> None:
        """
        `token_store` keeps the member's tokens between calls: in memory by default.
        `on_session_expired` runs when the API refuses the member's token and it cannot be
        renewed: send them back to the sign-in page.

        `storefront_key` (`sfk_…`) is sent in `X-Storefront-Key`: an external front needs
        it. `server_secret` (`sfs_…`), sent in `X-Storefront-Secret`, makes the API believe
        `visitor_ip`, sent in `X-Storefront-Visitor-IP`: rate limits and failed sign-ins
        are then counted per visitor. Take the address from your hosting platform, not from
        a header the visitor writes.
        """
        self._pool = _Pool(http_client)
        connection = _connection(self._pool, max_retries, max_retry_wait, timeout, {**(headers or {}), **_storefront_headers(storefront_key, server_secret, visitor_ip)})
        self._session = FrontSession(
            Transport(api_address(base_url, front_api.BASE_PATH), connection),
            token_store if token_store is not None else MemoryTokenStore(),
            on_session_expired,
        )
        super().__init__(self._session)

    def __enter__(self) -> FrontClient:
        return self

    def session_expires_at(self) -> int | None:
        """When the member's access token expires, in seconds since the epoch; None when no
        member is signed in or the API gave no lifetime."""
        return self._session.expires_at()

    def renew_session(self) -> bool:
        """Renews the member's tokens now, before the access token expires. A call refused
        with an expired token already renews on its own. True when renewed; False when no
        member is signed in, or when the refresh token was refused, which ends the session
        and runs `on_session_expired`."""
        return self._session.renew()

    def request(
        self,
        method: HttpMethod,
        path: str,
        *,
        query: Mapping[str, object] | None = None,
        body: object = None,
        auth: OperationAuth = "optional",
        options: RequestOptions | None = None,
    ) -> Any:
        """Calls an operation the SDK does not cover yet, with the same token, retries and
        errors. `path` is relative to the API: `/categories`, not `/front_api/v1/categories`."""
        return self._session.call(Call(operation="request", method=method, path=path, auth=auth, query=query, body=body), options)


class _KeyCaller:
    """Sends every call with the key and the secret, as HTTP Basic credentials."""

    def __init__(self, transport: Transport, key: str, secret: str) -> None:
        if not key or not secret:
            raise ValueError("An API key and its secret are both needed.")
        self._transport = transport
        self._authorization = "Basic " + base64.b64encode(f"{key}:{secret}".encode()).decode()

    def call(self, call: Call, options: RequestOptions | None = None) -> object:
        headers = {} if call.auth == "none" else {"Authorization": self._authorization}
        response = self._transport.send(call.method, call.path, query=call.query, body=call.body, headers=headers, options=options)
        return response.body


class AdminClient(admin_api.AdminApi, _Closable):
    """The Admin API, for the whole marketplace, with an administrator's key and secret."""

    def __init__(
        self,
        base_url: str,
        *,
        key: str,
        secret: str,
        max_retries: int = 2,
        max_retry_wait: float = 60.0,
        timeout: float | None = _DEFAULT_TIMEOUT,
        headers: Mapping[str, str] | None = None,
        http_client: httpx.Client | None = None,
    ) -> None:
        self._pool = _Pool(http_client)
        connection = _connection(self._pool, max_retries, max_retry_wait, timeout, headers)
        self._caller = _KeyCaller(Transport(api_address(base_url, admin_api.BASE_PATH), connection), key, secret)
        super().__init__(self._caller)

    def __enter__(self) -> AdminClient:
        return self

    def request(
        self,
        method: HttpMethod,
        path: str,
        *,
        query: Mapping[str, object] | None = None,
        body: object = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Calls an operation the SDK does not cover yet, with the same credentials, retries
        and errors. `path` is relative to the API: `/listings`, not `/api/v1/listings`."""
        return self._caller.call(Call(operation="request", method=method, path=path, auth="required", query=query, body=body), options)


class PartnersClient(partners_api.PartnersApi, _Closable):
    """The Partners API, for one seller, with the key and secret of their account."""

    def __init__(
        self,
        base_url: str,
        *,
        key: str,
        secret: str,
        max_retries: int = 2,
        max_retry_wait: float = 60.0,
        timeout: float | None = _DEFAULT_TIMEOUT,
        headers: Mapping[str, str] | None = None,
        http_client: httpx.Client | None = None,
    ) -> None:
        self._pool = _Pool(http_client)
        connection = _connection(self._pool, max_retries, max_retry_wait, timeout, headers)
        self._caller = _KeyCaller(Transport(api_address(base_url, partners_api.BASE_PATH), connection), key, secret)
        super().__init__(self._caller)

    def __enter__(self) -> PartnersClient:
        return self

    def request(
        self,
        method: HttpMethod,
        path: str,
        *,
        query: Mapping[str, object] | None = None,
        body: object = None,
        options: RequestOptions | None = None,
    ) -> Any:
        """Calls an operation the SDK does not cover yet, with the same credentials, retries
        and errors. `path` is relative to the API: `/stores`, not `/api/partners/v1/stores`."""
        return self._caller.call(Call(operation="request", method=method, path=path, auth="required", query=query, body=body), options)


class Kreezalid(_Closable):
    """One client per marketplace, with a namespace per API, over one connection pool."""

    front: FrontClient

    def __init__(
        self,
        base_url: str,
        *,
        admin_key: str | None = None,
        admin_secret: str | None = None,
        partner_key: str | None = None,
        partner_secret: str | None = None,
        token_store: TokenStore | None = None,
        on_session_expired: Callable[[AuthenticationError], None] | None = None,
        storefront_key: str | None = None,
        server_secret: str | None = None,
        visitor_ip: str | None = None,
        max_retries: int = 2,
        max_retry_wait: float = 60.0,
        timeout: float | None = _DEFAULT_TIMEOUT,
        headers: Mapping[str, str] | None = None,
        http_client: httpx.Client | None = None,
    ) -> None:
        self._pool = _Pool(http_client)
        self.front = FrontClient(
            base_url,
            token_store=token_store,
            on_session_expired=on_session_expired,
            storefront_key=storefront_key,
            server_secret=server_secret,
            visitor_ip=visitor_ip,
            max_retries=max_retries,
            max_retry_wait=max_retry_wait,
            timeout=timeout,
            headers=headers,
            http_client=self._pool.client,
        )
        self._admin: AdminClient | None = None
        self._partners: PartnersClient | None = None
        if admin_key is not None or admin_secret is not None:
            self._admin = AdminClient(
                base_url,
                key=admin_key or "",
                secret=admin_secret or "",
                max_retries=max_retries,
                max_retry_wait=max_retry_wait,
                timeout=timeout,
                headers=headers,
                http_client=self._pool.client,
            )
        if partner_key is not None or partner_secret is not None:
            self._partners = PartnersClient(
                base_url,
                key=partner_key or "",
                secret=partner_secret or "",
                max_retries=max_retries,
                max_retry_wait=max_retry_wait,
                timeout=timeout,
                headers=headers,
                http_client=self._pool.client,
            )

    def __enter__(self) -> Kreezalid:
        return self

    @property
    def admin(self) -> AdminClient:
        """The Admin API. Needs `admin_key` and `admin_secret`."""
        if self._admin is None:
            raise AttributeError("The admin namespace needs an administrator's key and secret: Kreezalid(base_url, admin_key=..., admin_secret=...).")
        return self._admin

    @property
    def partners(self) -> PartnersClient:
        """The Partners API. Needs `partner_key` and `partner_secret`."""
        if self._partners is None:
            raise AttributeError("The partners namespace needs a seller's key and secret: Kreezalid(base_url, partner_key=..., partner_secret=...).")
        return self._partners


def _connection(
    pool: _Pool,
    max_retries: int,
    max_retry_wait: float,
    timeout: float | None,
    headers: Mapping[str, str] | None,
) -> Connection:
    return Connection(client=pool.client, max_retries=max_retries, max_retry_wait=max_retry_wait, timeout=timeout, headers=headers)


def _storefront_headers(storefront_key: str | None, server_secret: str | None, visitor_ip: str | None) -> dict[str, str]:
    """The headers that tell the API which front calls."""
    headers: dict[str, str] = {}
    if storefront_key:
        headers["X-Storefront-Key"] = storefront_key
    if server_secret:
        headers["X-Storefront-Secret"] = server_secret
        if visitor_ip:
            headers["X-Storefront-Visitor-IP"] = visitor_ip
    return headers
