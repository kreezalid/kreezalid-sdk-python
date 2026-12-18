# Every failed call raises a KreezalidError. A program reads `code`, stable across
# versions; `message` is written for a person and may change.

from __future__ import annotations

from collections.abc import Mapping
from typing import TypedDict

import httpx


class KreezalidError(Exception):
    """A call to a Kreezalid API failed."""

    status: int
    """The HTTP status, or 0 when no response came back."""
    code: str
    """Stable code of the error, such as `invalid_token` or `validation_failed`."""
    message: str
    body: object
    """The response body as received, for what the error does not carry."""
    headers: httpx.Headers | None

    def __init__(
        self,
        *,
        status: int,
        code: str,
        message: str,
        body: object = None,
        headers: httpx.Headers | None = None,
    ) -> None:
        super().__init__(message)
        self.status = status
        self.code = code
        self.message = message
        self.body = body
        self.headers = headers


class FieldError(TypedDict):
    """One field the API refused, on a 422."""

    field: str
    """The field, dotted when nested: `attributes.color`."""
    code: str
    message: str


class ValidationError(KreezalidError):
    """422: the request was understood and refused, nothing saved."""

    fields: dict[str, str]
    """The message of each refused field, by field."""
    errors: list[FieldError]
    """Each refused field, with its code and, for an attribute value, the closest option."""

    def __init__(
        self,
        *,
        status: int,
        code: str,
        message: str,
        body: object = None,
        headers: httpx.Headers | None = None,
    ) -> None:
        super().__init__(status=status, code=code, message=message, body=body, headers=headers)
        self.errors = _field_errors(body)
        self.fields = {}
        for error in self.errors:
            self.fields.setdefault(error["field"], error["message"])


class AuthenticationError(KreezalidError):
    """401: no credentials where the operation needs them, or credentials refused."""


class ForbiddenError(KreezalidError):
    """403: the credentials are valid but do not allow this operation."""


class NotFoundError(KreezalidError):
    """404: nothing at this address, or something that belongs to someone else."""


class RateLimitError(KreezalidError):
    """429: too many requests."""

    retry_after: int | None
    """Seconds to wait before the next request, when the API said."""

    def __init__(
        self,
        *,
        status: int,
        code: str,
        message: str,
        body: object = None,
        headers: httpx.Headers | None = None,
        retry_after: int | None = None,
    ) -> None:
        super().__init__(status=status, code=code, message=message, body=body, headers=headers)
        self.retry_after = retry_after


class ApiError(KreezalidError):
    """Any other failed response: 400, 405, 413, 5xx."""


class NetworkError(KreezalidError):
    """No response: the network failed, or the request timed out (`code` is `timeout`)."""


_CODES = {
    400: "bad_request",
    401: "invalid_token",
    403: "forbidden",
    404: "not_found",
    405: "method_not_allowed",
    409: "conflict",
    413: "payload_too_large",
    422: "validation_failed",
    429: "rate_limited",
    500: "server_error",
    501: "not_implemented",
    502: "bad_gateway",
    503: "service_unavailable",
    504: "gateway_timeout",
}


def error_from_response(status: int, headers: httpx.Headers, body: object, retry_after: int | None) -> KreezalidError:
    """The error for a failed response. The Front API names its error in `error`; the Admin
    and Partners APIs only repeat the status, so the code is derived from it there."""
    fields: Mapping[str, object] = body if isinstance(body, dict) else {}
    error = fields.get("error")
    code = error if isinstance(error, str) and error != "" else _CODES.get(status, f"http_{status}")
    written = fields.get("message")
    if isinstance(written, str) and written != "":
        message = written
    elif isinstance(body, str) and body.strip() != "" and len(body) <= 200:
        message = body.strip()
    else:
        message = f"The API answered {status}."

    if status == 401:
        return AuthenticationError(status=status, code=code, message=message, body=body, headers=headers)
    if status == 403:
        return ForbiddenError(status=status, code=code, message=message, body=body, headers=headers)
    if status == 404:
        return NotFoundError(status=status, code=code, message=message, body=body, headers=headers)
    if status == 422:
        return ValidationError(status=status, code=code, message=message, body=body, headers=headers)
    if status == 429:
        return RateLimitError(status=status, code=code, message=message, body=body, headers=headers, retry_after=retry_after)
    return ApiError(status=status, code=code, message=message, body=body, headers=headers)


def _field_errors(body: object) -> list[FieldError]:
    """The refused fields of a 422. The Admin and Partners APIs name a refused attribute
    value by its attribute (`{attribute: "brand", value, closest}`): it becomes the field
    `attributes.brand`, as the Front API names it."""
    errors = body.get("errors") if isinstance(body, dict) else None
    if not isinstance(errors, list):
        return []
    read: list[FieldError] = []
    for entry in errors:
        if not isinstance(entry, dict) or not isinstance(entry.get("message"), str):
            continue
        code = entry.get("code")
        if isinstance(entry.get("field"), str):
            name = entry["field"]
        elif isinstance(entry.get("attribute"), str):
            name = f"attributes.{entry['attribute']}"
        else:
            continue
        # The other keys (`value`, `closest`) stay, for a program that reads them.
        read.append({**entry, "field": name, "code": code if isinstance(code, str) else "invalid", "message": entry["message"]})
    return read
