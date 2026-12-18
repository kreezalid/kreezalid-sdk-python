from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass, field

import httpx

BASE_URL = "https://good-karma.mykreezalid.com"


@dataclass
class Recorded:
    """What a fake API received, and the answers it gives in turn."""

    answers: list[httpx.Response | Callable[[httpx.Request], httpx.Response]]
    requests: list[httpx.Request] = field(default_factory=list)

    def handler(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        if not self.answers:
            raise AssertionError(f"Unexpected request: {request.method} {request.url}")
        answer = self.answers.pop(0)
        return answer(request) if callable(answer) else answer

    def client(self) -> httpx.Client:
        return httpx.Client(transport=httpx.MockTransport(self.handler))


def json_response(status: int, body: object, headers: dict[str, str] | None = None) -> httpx.Response:
    return httpx.Response(status, content=json.dumps(body).encode(), headers={"Content-Type": "application/json", **(headers or {})})


def body_of(request: httpx.Request) -> object:
    return json.loads(request.content) if request.content else None
