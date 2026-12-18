# What the generated operations need from the hand-written core: a way to send a call,
# and helpers to read what comes back.

from __future__ import annotations

from collections.abc import Callable, Iterator, Mapping
from dataclasses import dataclass
from typing import Generic, Literal, Protocol, TypedDict, TypeVar
from urllib.parse import quote

from .errors import KreezalidError, NotFoundError

HttpMethod = Literal["GET", "POST", "PUT", "PATCH", "DELETE"]

OperationAuth = Literal["required", "optional", "none"]
"""How a call uses the credentials of its API. `optional` sends them when there are
some; `none` never does, for the operations the API refuses to a signed-in member."""

T = TypeVar("T")
P = TypeVar("P")


@dataclass(frozen=True)
class Call:
    operation: str
    """The operationId in the API's specification."""
    method: HttpMethod
    path: str
    """Relative to the API's base path, parameters already in place."""
    auth: OperationAuth
    query: Mapping[str, object] | None = None
    body: object = None
    """None sends no body."""


class RequestOptions(TypedDict, total=False):
    headers: Mapping[str, str]
    """Sent with this request only, over the client's own."""
    timeout: float | None
    """Seconds before this request is abandoned, instead of the client's timeout. None waits."""


class Caller(Protocol):
    def call(self, call: Call, options: RequestOptions | None = None) -> object: ...


@dataclass(frozen=True)
class Page(Generic[T, P]):
    """One page of a list, as the API sends it."""

    data: list[T]
    pagination: P
    """The API's paging information, unchanged."""
    has_more: bool
    """Whether another page follows: request it with `page` set to the next number."""


def segment(value: str | int) -> str:
    return quote(str(value), safe="")


def field(body: object, name: str) -> object:
    """The resource the API wrapped under its name (`{"listing": {...}}`). A body without
    it breaks the API's contract: better an error here than None typed as a listing."""
    if not isinstance(body, dict) or name not in body:
        raise _unexpected(f"The response has no `{name}` field.", body)
    return body[name]


def page(body: object, name: str) -> Page[object, object]:
    data = field(body, name)
    if not isinstance(data, list):
        raise _unexpected(f"The response's `{name}` field is not a list.", body)
    assert isinstance(body, dict)
    pagination = body.get("pagination")
    has_more = isinstance(pagination, dict) and pagination.get("nextPage") is True
    return Page(data=data, pagination=pagination if pagination is not None else {}, has_more=has_more)


def iterate(load: Callable[[int], Page[T, P]]) -> Iterator[T]:
    """Every item of a list, page after page from the first, one request per page, sent
    when the caller reaches it.

    An item already handed over is not handed over again: the lists are sorted, most
    often newest first, so an item added while they are read pushes the others down and
    the next page starts with the last item of the previous one. An item removed meanwhile
    does the opposite, and the one that moves up onto the page already read is missed: no
    reading by pages can avoid that.
    """
    seen: set[str | int] = set()
    number = 1
    while True:
        try:
            current = load(number)
        except NotFoundError:
            # Items removed meanwhile can leave fewer pages than the previous one announced.
            if number > 1:
                return
            raise
        served = current.pagination.get("currentPage") if isinstance(current.pagination, dict) else None
        if isinstance(served, int) and not isinstance(served, bool) and served != number:
            # An API that ignores `page` would hand over its first page forever.
            raise _unexpected(f"Page {number} was asked for and page {served} came back.", current.pagination)
        for item in current.data:
            identifier = item.get("id") if isinstance(item, dict) else None
            if isinstance(identifier, (int, str)) and not isinstance(identifier, bool):
                if identifier in seen:
                    continue
                seen.add(identifier)
            yield item
        if not current.has_more or not current.data:
            return
        number += 1


def _unexpected(message: str, body: object) -> KreezalidError:
    return KreezalidError(status=200, code="unexpected_response", message=message, body=body)
