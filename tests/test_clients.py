from __future__ import annotations

import base64

import httpx
import pytest

from kreezalid import AdminClient, Kreezalid, KreezalidError, NotFoundError, PartnersClient
from kreezalid.admin import Order

from .helpers import BASE_URL, Recorded, body_of, json_response


def page_of(orders: list[Order], number: int, next_page: bool) -> httpx.Response:
    return json_response(200, {"orders": orders, "pagination": {"currentPage": number, "nextPage": next_page}})


def test_key_and_secret_go_as_basic_credentials() -> None:
    recorded = Recorded([json_response(200, {"order": {"id": 12}})])
    admin = AdminClient(BASE_URL, key="key", secret="sécret", http_client=recorded.client())

    assert admin.orders.get(12)["id"] == 12

    request = recorded.requests[0]
    assert str(request.url) == f"{BASE_URL}/api/v1/orders/12"
    assert request.headers["Authorization"] == "Basic " + base64.b64encode("key:sécret".encode()).decode()


def test_path_parameters_are_encoded() -> None:
    recorded = Recorded([json_response(200, {"success": True})])
    AdminClient(BASE_URL, key="k", secret="s", http_client=recorded.client()).collection_models.delete("a/b c")
    assert recorded.requests[0].url.raw_path == b"/api/v1/collection-models/a%2Fb%20c"


def test_iterate_reads_every_page_once() -> None:
    recorded = Recorded(
        [
            page_of([{"id": 3}, {"id": 2}], 1, True),
            # An order added meanwhile pushed order 2 onto the second page.
            page_of([{"id": 2}, {"id": 1}], 2, False),
        ]
    )
    admin = AdminClient(BASE_URL, key="k", secret="s", http_client=recorded.client())

    ids = [order["id"] for order in admin.orders.iterate(status="accepted")]

    assert ids == [3, 2, 1]
    first, second = recorded.requests
    assert first.url.params["limit"] == "100"
    assert first.url.params["status"] == "accepted"
    assert first.url.params["page"] == "1"
    assert second.url.params["page"] == "2"


def test_iterate_stops_on_a_page_gone_meanwhile() -> None:
    recorded = Recorded([page_of([{"id": 1}], 1, True), json_response(404, {"message": "Not found"})])
    admin = AdminClient(BASE_URL, key="k", secret="s", http_client=recorded.client())
    assert [order["id"] for order in admin.orders.iterate()] == [1]


def test_iterate_raises_when_the_api_ignores_the_page() -> None:
    recorded = Recorded([page_of([{"id": 1}], 1, True), page_of([{"id": 2}], 1, True)])
    admin = AdminClient(BASE_URL, key="k", secret="s", http_client=recorded.client())
    with pytest.raises(KreezalidError) as raised:
        list(admin.orders.iterate())
    assert raised.value.code == "unexpected_response"


def test_a_first_page_not_found_is_raised() -> None:
    recorded = Recorded([json_response(404, {"message": "Not found"})])
    admin = AdminClient(BASE_URL, key="k", secret="s", http_client=recorded.client())
    with pytest.raises(NotFoundError):
        list(admin.orders.iterate())


def test_a_page_with_its_pagination() -> None:
    recorded = Recorded([page_of([{"id": 1}], 1, False)])
    page = AdminClient(BASE_URL, key="k", secret="s", http_client=recorded.client()).orders.list(limit=5)
    assert page.data == [{"id": 1}]
    assert page.has_more is False
    assert page.pagination.get("currentPage") == 1


def test_request_for_an_operation_not_covered() -> None:
    recorded = Recorded([json_response(200, {"stores": []})])
    partners = PartnersClient(BASE_URL, key="k", secret="s", http_client=recorded.client())
    assert partners.request("POST", "/stores/search", query={"q": "laine"}, body={"page": 1}) == {"stores": []}
    request = recorded.requests[0]
    assert str(request.url) == f"{BASE_URL}/api/partners/v1/stores/search?q=laine"
    assert body_of(request) == {"page": 1}


def test_a_missing_namespace_says_what_it_needs() -> None:
    with Kreezalid(BASE_URL) as kreezalid:
        with pytest.raises(AttributeError, match="admin_key"):
            kreezalid.admin  # noqa: B018
        with pytest.raises(AttributeError, match="partner_key"):
            kreezalid.partners  # noqa: B018


def test_one_pool_for_the_three_apis() -> None:
    recorded = Recorded([json_response(200, {"categories": []}), json_response(200, {"order": {"id": 1}})])
    lent = recorded.client()
    with Kreezalid(BASE_URL, admin_key="k", admin_secret="s", http_client=lent) as kreezalid:
        kreezalid.front.categories.list()
        kreezalid.admin.orders.get(1)
    assert len(recorded.requests) == 2
    # Lent by the application: the application closes it.
    assert not lent.is_closed


def test_its_own_pool_is_closed_with_the_client() -> None:
    kreezalid = Kreezalid(BASE_URL)
    pool = kreezalid._pool.client
    with kreezalid:
        pass
    assert pool.is_closed


def test_an_address_without_scheme_is_refused() -> None:
    with pytest.raises(ValueError, match="https://acme.mykreezalid.com"):
        Kreezalid("acme.mykreezalid.com")


def test_an_address_that_already_names_the_api() -> None:
    recorded = Recorded([json_response(200, {"order": {"id": 1}})])
    AdminClient(f"{BASE_URL}/api/v1/", key="k", secret="s", http_client=recorded.client()).orders.get(1)
    assert str(recorded.requests[0].url) == f"{BASE_URL}/api/v1/orders/1"


def test_key_without_secret_is_refused() -> None:
    with pytest.raises(ValueError, match="key and its secret"):
        Kreezalid(BASE_URL, admin_key="k")
