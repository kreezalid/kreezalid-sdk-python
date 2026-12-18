from __future__ import annotations

import json
import random
import time
from collections.abc import Callable, Mapping
from dataclasses import dataclass
from email.utils import parsedate_to_datetime
from importlib.metadata import PackageNotFoundError, version

import httpx

from .errors import KreezalidError, NetworkError, error_from_response
from .operation import HttpMethod, RequestOptions

_RETRIED = {429, 503}

try:
    _USER_AGENT = f"kreezalid-python/{version('kreezalid')}"
except PackageNotFoundError:  # pragma: no cover - run from a checkout, not installed
    _USER_AGENT = "kreezalid-python"


@dataclass(frozen=True)
class Response:
    status: int
    headers: httpx.Headers
    body: object
    """Decoded JSON, the text of another body, or None when there is none."""


@dataclass(frozen=True)
class Connection:
    """What a client shares with every request it sends."""

    client: httpx.Client
    max_retries: int = 2
    """New attempts after a 429 or a 503."""
    max_retry_wait: float = 60.0
    """Longest wait in seconds before a new attempt. A `Retry-After` beyond it is not
    waited for: the error is raised at once. 60 is the API's per-minute window; a daily
    limit asks for hours."""
    timeout: float | None = 30.0
    headers: Mapping[str, str] | None = None
    sleep: Callable[[float], None] = time.sleep
    random: Callable[[], float] = random.random


class Transport:
    """Sends requests to one API: JSON in and out, errors raised as KreezalidError, and a
    new attempt after a 429 or a 503. Credentials are added by the caller."""

    def __init__(self, base_url: str, connection: Connection) -> None:
        self.base_url = base_url.rstrip("/")
        self._connection = connection

    def send(
        self,
        method: HttpMethod,
        path: str,
        *,
        query: Mapping[str, object] | None = None,
        body: object = None,
        headers: Mapping[str, str] | None = None,
        options: RequestOptions | None = None,
    ) -> Response:
        connection = self._connection
        sent: dict[str, str] = {"Accept": "application/json", "User-Agent": _USER_AGENT}
        sent.update(connection.headers or {})
        sent.update(headers or {})
        sent.update((options or {}).get("headers") or {})
        content: bytes | None = None
        if body is not None:
            content = json.dumps(body, ensure_ascii=False).encode()
            sent["Content-Type"] = "application/json"
        if method != "GET":
            # The API refuses a write signed by its session cookie unless it comes with JSON
            # or this header: the guard against a form posted from another site.
            sent["X-Requested-With"] = "XMLHttpRequest"
        timeout = (options or {}).get("timeout", connection.timeout)
        url = self.url(path)
        params = httpx.QueryParams(query_pairs(query)) if query is not None else None

        attempt = 0
        while True:
            response = self._exchange(method, url, params, content, sent, timeout)
            if 200 <= response.status < 300:
                return response
            retry_after = parse_retry_after(response.headers.get("Retry-After"))
            error = error_from_response(response.status, response.headers, response.body, retry_after)
            if response.status not in _RETRIED or attempt >= connection.max_retries:
                raise error
            wait = retry_after if retry_after is not None else self._backoff(attempt)
            if wait > connection.max_retry_wait:
                raise error
            connection.sleep(wait)
            attempt += 1

    def url(self, path: str) -> str:
        return f"{self.base_url}{path if path.startswith('/') else '/' + path}"

    def _backoff(self, attempt: int) -> float:
        """Seconds before attempt `attempt + 1`, when the API did not say: 1, then 2, give or take a fifth."""
        return float(2**attempt) * (0.8 + 0.4 * self._connection.random())

    def _exchange(
        self,
        method: HttpMethod,
        url: str,
        params: httpx.QueryParams | None,
        content: bytes | None,
        headers: dict[str, str],
        timeout: float | None,
    ) -> Response:
        try:
            response = self._connection.client.request(method, url, params=params, content=content, headers=headers, timeout=timeout)
        except httpx.TimeoutException as error:
            raise NetworkError(status=0, code="timeout", message=f"No response within {timeout} seconds.") from error
        except httpx.TransportError as error:
            raise NetworkError(status=0, code="connection_failed", message=f"The request to {url} failed.") from error

        text = response.text
        body: object = None
        if text != "":
            if "json" in response.headers.get("Content-Type", ""):
                try:
                    body = json.loads(text)
                except ValueError as error:
                    if response.is_success:
                        raise KreezalidError(
                            status=response.status_code,
                            code="unexpected_response",
                            message="The response announced JSON and is not.",
                            body=text,
                            headers=response.headers,
                        ) from error
                    body = text
            else:
                body = text
        return Response(status=response.status_code, headers=response.headers, body=body)


def query_pairs(query: Mapping[str, object]) -> list[tuple[str, str | int | float | bool | None]]:
    """`key=value` pairs the platform reads back: a list as `key[]=a&key[]=b`, a dict as
    `key[name]=value` (nested as deep as it goes), True and False as words, and nothing
    for None."""
    pairs: list[tuple[str, str | int | float | bool | None]] = []

    def add(key: str, value: object) -> None:
        if value is None:
            return
        if isinstance(value, (list, tuple)):
            for item in value:
                add(f"{key}[]", item)
        elif isinstance(value, Mapping):
            for name, item in value.items():
                add(f"{key}[{name}]", item)
        elif isinstance(value, bool):
            pairs.append((key, "true" if value else "false"))
        else:
            pairs.append((key, str(value)))

    for key, value in query.items():
        add(key, value)
    return pairs


def parse_retry_after(value: str | None, now: float | None = None) -> int | None:
    """`Retry-After` in seconds, given as a number of seconds or as a date."""
    if value is None or value.strip() == "":
        return None
    text = value.strip()
    if text.isdigit():
        return int(text)
    try:
        date = parsedate_to_datetime(text)
    except (TypeError, ValueError):
        return None
    seconds = date.timestamp() - (time.time() if now is None else now)
    return max(0, int(-(-seconds // 1)))
