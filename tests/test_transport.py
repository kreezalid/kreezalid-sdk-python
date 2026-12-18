from __future__ import annotations

import httpx
import pytest

from kreezalid import (
    ApiError,
    AuthenticationError,
    ForbiddenError,
    KreezalidError,
    NetworkError,
    NotFoundError,
    RateLimitError,
    ValidationError,
)
from kreezalid._core.transport import Connection, Transport, parse_retry_after, query_pairs

from .helpers import BASE_URL, Recorded, body_of, json_response


def transport(recorded: Recorded, waits: list[float], **options: object) -> Transport:
    connection = Connection(client=recorded.client(), sleep=waits.append, random=lambda: 0.5, **options)  # type: ignore[arg-type]
    return Transport(f"{BASE_URL}/api/v1", connection)


def test_sends_json_and_marks_writes() -> None:
    recorded = Recorded([json_response(200, {"ok": True})])
    response = transport(recorded, []).send("POST", "/orders", body={"status": "accepted"}, query={"locale": "fr"})

    request = recorded.requests[0]
    assert response.body == {"ok": True}
    assert str(request.url) == f"{BASE_URL}/api/v1/orders?locale=fr"
    assert body_of(request) == {"status": "accepted"}
    assert request.headers["Content-Type"] == "application/json"
    assert request.headers["X-Requested-With"] == "XMLHttpRequest"
    assert request.headers["User-Agent"].startswith("kreezalid-python")


def test_a_read_is_not_marked_and_has_no_body() -> None:
    recorded = Recorded([json_response(200, {})])
    transport(recorded, []).send("GET", "/orders")

    request = recorded.requests[0]
    assert "X-Requested-With" not in request.headers
    assert request.content == b""


def test_query_as_the_platform_reads_it() -> None:
    pairs = query_pairs({"ids": [3, 4], "filter": {"status": "published", "price": {"min": 10}}, "online": True, "page": None})
    assert pairs == [
        ("ids[]", "3"),
        ("ids[]", "4"),
        ("filter[status]", "published"),
        ("filter[price][min]", "10"),
        ("online", "true"),
    ]


def test_retries_a_429_after_retry_after() -> None:
    recorded = Recorded([json_response(429, {"error": "rate_limited"}, {"Retry-After": "3"}), json_response(200, {"done": 1})])
    waits: list[float] = []
    assert transport(recorded, waits).send("GET", "/orders").body == {"done": 1}
    assert waits == [3]


def test_retries_a_503_twice_with_backoff_then_raises() -> None:
    recorded = Recorded([json_response(503, {}), json_response(503, {}), json_response(503, {})])
    waits: list[float] = []
    with pytest.raises(ApiError) as raised:
        transport(recorded, waits).send("GET", "/orders")
    assert raised.value.status == 503
    assert raised.value.code == "service_unavailable"
    assert waits == [1.0, 2.0]
    assert len(recorded.requests) == 3


def test_does_not_wait_beyond_the_ceiling() -> None:
    recorded = Recorded([json_response(429, {"error": "rate_limited"}, {"Retry-After": "86400"})])
    waits: list[float] = []
    with pytest.raises(RateLimitError) as raised:
        transport(recorded, waits).send("GET", "/orders")
    assert raised.value.retry_after == 86400
    assert waits == []


def test_never_sends_another_request_twice() -> None:
    recorded = Recorded([json_response(500, {"message": "Boom"})])
    with pytest.raises(ApiError) as raised:
        transport(recorded, []).send("POST", "/orders", body={})
    assert raised.value.message == "Boom"
    assert len(recorded.requests) == 1


def test_no_retry_when_disabled() -> None:
    recorded = Recorded([json_response(429, {}, {"Retry-After": "1"})])
    with pytest.raises(RateLimitError):
        transport(recorded, [], max_retries=0).send("GET", "/orders")


@pytest.mark.parametrize(
    ("status", "body", "kind", "code"),
    [
        (401, {"error": "invalid_token", "message": "Expired."}, AuthenticationError, "invalid_token"),
        (403, {"error": "storefront_closed", "message": "Closed."}, ForbiddenError, "storefront_closed"),
        (403, {"success": False, "message": "Access denied"}, ForbiddenError, "forbidden"),
        (404, {"message": "Not found"}, NotFoundError, "not_found"),
        (400, "Bad", ApiError, "bad_request"),
        (418, {}, ApiError, "http_418"),
    ],
)
def test_error_class_follows_the_status(status: int, body: object, kind: type[KreezalidError], code: str) -> None:
    response = json_response(status, body) if isinstance(body, dict) else httpx.Response(status, text=str(body))
    with pytest.raises(kind) as raised:
        transport(Recorded([response]), []).send("GET", "/orders")
    assert raised.value.code == code
    assert raised.value.status == status


def test_validation_error_reads_front_and_attribute_fields() -> None:
    body = {
        "error": "validation_failed",
        "message": "Invalid.",
        "errors": [
            {"field": "title", "code": "required", "message": "Required."},
            {"attribute": "brand", "value": "Adidaz", "closest": "Adidas", "message": "Unknown option."},
        ],
    }
    with pytest.raises(ValidationError) as raised:
        transport(Recorded([json_response(422, body)]), []).send("POST", "/listings", body={})
    assert raised.value.fields == {"title": "Required.", "attributes.brand": "Unknown option."}
    assert raised.value.errors[1]["code"] == "invalid"
    assert raised.value.errors[1].get("closest") == "Adidas"


def test_timeout_is_a_network_error() -> None:
    def slow(request: httpx.Request) -> httpx.Response:
        raise httpx.ReadTimeout("slow", request=request)

    with pytest.raises(NetworkError) as raised:
        transport(Recorded([slow]), []).send("GET", "/orders")
    assert raised.value.code == "timeout"
    assert raised.value.status == 0


def test_json_announced_and_broken() -> None:
    response = httpx.Response(200, content=b"{oops", headers={"Content-Type": "application/json"})
    with pytest.raises(KreezalidError) as raised:
        transport(Recorded([response]), []).send("GET", "/orders")
    assert raised.value.code == "unexpected_response"


def test_retry_after_as_a_date() -> None:
    assert parse_retry_after("Wed, 21 Oct 2026 07:28:00 GMT", now=1792567670.0) == 10
    assert parse_retry_after("soon") is None
    assert parse_retry_after(None) is None
