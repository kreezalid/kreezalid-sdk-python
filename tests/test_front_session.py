from __future__ import annotations

import json
import threading

import httpx
import pytest

from kreezalid import AuthenticationError, FrontClient, MemoryTokenStore, NetworkError

from .helpers import BASE_URL, Recorded, body_of, json_response

TOKENS = {"token": "access-1", "refresh_token": "refresh-1", "expires_in": 3600}
REFUSED = json_response(401, {"code": 401, "status": "error", "error": "invalid_token", "message": "Expired."})


def front(recorded: Recorded, store: MemoryTokenStore | None = None, expired: list[AuthenticationError] | None = None) -> FrontClient:
    return FrontClient(
        BASE_URL,
        token_store=store,
        on_session_expired=expired.append if expired is not None else None,
        http_client=recorded.client(),
    )


def stored(token: str, refresh: str | None = "refresh-1") -> MemoryTokenStore:
    return MemoryTokenStore(json.dumps({"token": token, "refresh_token": refresh}) if refresh else token)


def test_login_keeps_the_pair_and_sends_the_token_after() -> None:
    recorded = Recorded([json_response(200, TOKENS), json_response(200, {"user": {"id": 7}})])
    store = MemoryTokenStore()
    client = front(recorded, store)

    client.auth.login({"email": "claire.martin@example.com", "password": "secret"})
    assert client.auth.me()["user"]["id"] == 7

    login, me = recorded.requests
    assert "Authorization" not in login.headers
    assert str(login.url) == f"{BASE_URL}/front_api/v1/auth/login"
    assert me.headers["Authorization"] == "Bearer access-1"
    kept = json.loads(store.get() or "")
    assert kept["token"] == "access-1"
    assert kept["refresh_token"] == "refresh-1"
    assert client.session_expires_at() == kept["expires_at"]


def test_a_refused_token_is_renewed_once_and_the_call_sent_again() -> None:
    renewed = {"token": "access-2", "refresh_token": "refresh-2", "expires_in": 3600}
    recorded = Recorded([REFUSED, json_response(200, renewed), json_response(200, {"user": {"id": 7}})])
    store = stored("access-1")

    assert front(recorded, store).auth.me()["user"]["id"] == 7

    first, refresh, again = recorded.requests
    assert first.headers["Authorization"] == "Bearer access-1"
    assert str(refresh.url).endswith("/auth/refresh")
    assert body_of(refresh) == {"refresh_token": "refresh-1"}
    assert "Authorization" not in refresh.headers
    assert again.headers["Authorization"] == "Bearer access-2"
    assert json.loads(store.get() or "")["refresh_token"] == "refresh-2"


def test_a_refused_renewal_ends_the_session() -> None:
    recorded = Recorded([REFUSED, REFUSED])
    store = stored("access-1")
    expired: list[AuthenticationError] = []

    with pytest.raises(AuthenticationError):
        front(recorded, store, expired).auth.me()
    assert store.get() is None
    assert len(expired) == 1


def test_a_token_alone_is_never_renewed() -> None:
    recorded = Recorded([REFUSED])
    store = stored("access-1", refresh=None)
    expired: list[AuthenticationError] = []

    with pytest.raises(AuthenticationError):
        front(recorded, store, expired).auth.me()
    assert len(recorded.requests) == 1
    assert len(expired) == 1


def test_a_network_failure_during_renewal_keeps_the_session() -> None:
    def down(request: httpx.Request) -> httpx.Response:
        raise httpx.ConnectError("down", request=request)

    recorded = Recorded([REFUSED, down])
    store = stored("access-1")
    with pytest.raises(NetworkError):
        front(recorded, store).auth.me()
    assert json.loads(store.get() or "")["token"] == "access-1"


def test_logout_forgets_the_pair_even_when_the_token_is_refused() -> None:
    store = stored("access-1")
    front(Recorded([REFUSED]), store).auth.logout()
    assert store.get() is None

    store = stored("access-1")
    front(Recorded([httpx.Response(204)]), store).auth.logout()
    assert store.get() is None


def test_sign_in_operations_never_carry_the_token() -> None:
    recorded = Recorded([json_response(200, TOKENS)])
    front(recorded, stored("access-0")).auth.login({"email": "claire.martin@example.com", "password": "secret"})
    assert "Authorization" not in recorded.requests[0].headers


def test_threads_refused_together_renew_once() -> None:
    barrier = threading.Barrier(2)
    renewals: list[httpx.Request] = []
    lock = threading.Lock()

    def handler(request: httpx.Request) -> httpx.Response:
        if request.url.path.endswith("/auth/refresh"):
            with lock:
                renewals.append(request)
            return json_response(200, {"token": "access-2", "refresh_token": "refresh-2"})
        if request.headers["Authorization"] == "Bearer access-1":
            barrier.wait(timeout=5)
            return REFUSED
        return json_response(200, {"user": {"id": 7}})

    client = FrontClient(BASE_URL, token_store=stored("access-1"), http_client=httpx.Client(transport=httpx.MockTransport(handler)))
    results: list[int] = []
    threads = [threading.Thread(target=lambda: results.append(client.auth.me()["user"]["id"])) for _ in range(2)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(timeout=10)

    assert results == [7, 7]
    assert len(renewals) == 1


def test_renew_session_ahead_of_expiry() -> None:
    recorded = Recorded([json_response(200, {"token": "access-2", "refresh_token": "refresh-2", "expires_in": 60})])
    store = stored("access-1")
    assert front(recorded, store).renew_session() is True
    assert json.loads(store.get() or "")["token"] == "access-2"
    assert front(Recorded([]), MemoryTokenStore()).renew_session() is False


def test_storefront_headers() -> None:
    recorded = Recorded([json_response(200, {"categories": []})])
    client = FrontClient(
        BASE_URL,
        storefront_key="sfk_" + "a" * 40,
        server_secret="sfs_" + "b" * 64,
        visitor_ip="203.0.113.7",
        http_client=recorded.client(),
    )
    client.categories.list()
    headers = recorded.requests[0].headers
    assert headers["X-Storefront-Key"] == "sfk_" + "a" * 40
    assert headers["X-Storefront-Secret"] == "sfs_" + "b" * 64
    assert headers["X-Storefront-Visitor-IP"] == "203.0.113.7"


def test_visitor_ip_needs_the_server_secret() -> None:
    recorded = Recorded([json_response(200, {"categories": []})])
    FrontClient(BASE_URL, visitor_ip="203.0.113.7", http_client=recorded.client()).categories.list()
    assert "X-Storefront-Visitor-IP" not in recorded.requests[0].headers
