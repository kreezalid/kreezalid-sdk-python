# Where the Front API session of a member is kept between calls.
#
# A store holds one opaque string: the access token and the refresh token that renews it,
# written by the client. A store keeps it as it is and never reads it. The string is the
# one the TypeScript SDK writes, so both can share a store.

from __future__ import annotations

from typing import Protocol


class TokenStore(Protocol):
    def get(self) -> str | None: ...

    def set(self, value: str) -> None: ...

    def clear(self) -> None: ...


class MemoryTokenStore:
    """Lives as long as the client: scripts, tests, short-lived processes."""

    def __init__(self, initial: str | None = None) -> None:
        self._value = initial

    def get(self) -> str | None:
        return self._value

    def set(self, value: str) -> None:
        self._value = value

    def clear(self) -> None:
        self._value = None
