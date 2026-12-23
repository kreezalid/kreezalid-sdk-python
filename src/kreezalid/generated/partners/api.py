# Generated from partners-api.yaml. Do not edit.

from __future__ import annotations

import builtins as _builtins
from collections.abc import Iterator as _Iterator
from typing import cast as _cast

from ..._core import operation as _op
from .models import (
    Listing,
    ListingCreateResult,
    ListingInput,
    Order,
    Pagination,
    ShippingRates,
    Store,
    StoreInput,
    StoreWriteResult,
)
from .types import (
    ListingsDeleteResult,
    ListingsListAttributesItem,
    ListingsListCategoriesItem,
    ListingsListOrderTypesItem,
    ListingsUpdateResult,
    OrdersUpdateBody,
    OrdersUpdateResult,
    StoresDeleteResult,
)

__all__ = [
    "PartnersApi",
    "PartnersListings",
    "PartnersOrders",
    "PartnersShippingRates",
    "PartnersStores",
]


BASE_PATH = "/api/partners/v1"
"""Where the Partners API answers on a marketplace's address."""

VERSION = "1.0"


class PartnersApi:
    """The operations of the Partners API, by group. The client adds the base address and the credentials."""

    def __init__(self, caller: _op.Caller) -> None:
        self.listings = PartnersListings(caller)
        self.orders = PartnersOrders(caller)
        self.shipping_rates = PartnersShippingRates(caller)
        self.stores = PartnersStores(caller)


class PartnersListings:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def bulk_create(
        self,
        body: _builtins.list[ListingInput],
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[ListingCreateResult]:
        """Create several listings

        Creates several listings in one call. Send a JSON array of listings: each one follows exactly the rules of `POST /listings` and is created, or refused, on its own. The response lists one outcome per listing, in the order they were sent, always with HTTP status 200; a listing refused for its attribute values carries them in `errors`.
        """
        response = self._caller.call(
            _op.Call(
                operation="bulkCreateListings",
                method="POST",
                path="/listings/bulk",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('_builtins.list[ListingCreateResult]', _op.field(response, "responses"))

    def create(
        self,
        body: ListingInput,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ListingCreateResult:
        """Create listing

        Creates a listing for your vendor account. `POST /listings/add` is an alias of this endpoint.

        `title`, `description`, `price` and `category_id` are required and must not be empty (a price of 0 is refused). Instead of `category_id` you can send `category` as an object holding either the category `id` or its exact `title`. Without `order_type_id` or `order_type_url_token`, the first order type that the category and the seller's group allow is used (see `GET /listings/order_types`). An order type sent that they do not allow is replaced by the only one they allow, or refused with HTTP 422 when they allow several.

        New listings are approved and published right away. To create a draft instead, send `is_online: 0` and no `status`.

        The response comes with HTTP status 200: check `success`, and read `message` for the reason of a refusal (a missing field, an unknown category, an invalid store reference, a validation error). The exception is an attribute value refused by its attribute: HTTP 422, nothing saved, the refused values in `errors`. An order type that the listing's category or its seller's group does not allow is refused the same way, with the allowed ones in `order_types`. When the marketplace has reached the number of listings it may hold, the listing is refused with HTTP 403 and `error` `listings_cap_reached`. When it has reached the number of sellers it may hold and your vendor account has no listing yet, it is refused the same way with `sellers_cap_reached`.
        """
        response = self._caller.call(
            _op.Call(
                operation="addListing",
                method="POST",
                path="/listings",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('ListingCreateResult', response)

    def delete(
        self,
        id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ListingsDeleteResult:
        """Delete listing

        Deletes one of your listings. When the deletion fails, the response still has HTTP status 200, with `success: false` and the message `Error. No listing deleted.`
        """
        response = self._caller.call(
            _op.Call(
                operation="deleteListing",
                method="DELETE",
                path=f"/listings/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('ListingsDeleteResult', response)

    def get(self, id: int, /, *, options: _op.RequestOptions | None = None) -> Listing:
        """Retrieve listing

        Returns one of your listings, wrapped in a `product` key. Required yes/no attributes that have no value on the listing are filled in with their default value.
        """
        response = self._caller.call(
            _op.Call(
                operation="getListing",
                method="GET",
                path=f"/listings/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('Listing', _op.field(response, "product"))

    def list(
        self,
        *,
        admin_status: str | None = None,
        category_id: str | None = None,
        fields: str | None = None,
        order_type_id: str | None = None,
        status: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Listing, Pagination]:
        """Get listings

        Returns a paginated list of your listings, most recent first. Filter the results with the query parameters below; each filter takes a single value, a comma-separated list or an array (`status[]=draft&status[]=archived`). Reduce the payload by listing the fields you need in `fields` (for example `/listings?category_id=5,9&fields=id,title,price`): when it is omitted, every field is returned. Required yes/no attributes that have no value on a listing are filled in with their default value.
        """
        response = self._caller.call(
            _op.Call(
                operation="getListings",
                method="GET",
                path="/listings",
                auth="required",
                query={
                    "admin_status": admin_status,
                    "category_id": category_id,
                    "fields": fields,
                    "order_type_id": order_type_id,
                    "status": status,
                    "page": page,
                    "limit": limit,
                },
            ),
            options,
        )
        return _cast('_op.Page[Listing, Pagination]', _op.page(response, "listings"))

    def iterate(
        self,
        *,
        admin_status: str | None = None,
        category_id: str | None = None,
        fields: str | None = None,
        order_type_id: str | None = None,
        status: str | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[Listing]:
        """Every item of listings.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                admin_status=admin_status,
                category_id=category_id,
                fields=fields,
                order_type_id=order_type_id,
                status=status,
                page=number,
                limit=100 if limit is None else limit,
                options=options,
            )
        )

    def list_attributes(
        self,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[ListingsListAttributesItem]:
        """List listing attributes

        Lists every custom attribute the marketplace defines for listings, with the options of multiple-choice attributes. Send attribute values under the attribute's `alias` when you create or update a listing. The list is not paginated.
        """
        response = self._caller.call(
            _op.Call(
                operation="listListingAttributes",
                method="GET",
                path="/listings/attributes",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[ListingsListAttributesItem]', _op.field(response, "attributes"))

    def list_categories(
        self,
        *,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[ListingsListCategoriesItem]:
        """List categories

        Lists the marketplace's listing categories. Use a category's `id` as `category_id` when you create or update a listing.
        """
        response = self._caller.call(
            _op.Call(
                operation="listListingCategories",
                method="GET",
                path="/listings/categories",
                auth="required",
                query={"page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_builtins.list[ListingsListCategoriesItem]', _op.field(response, "categories"))

    def list_order_types(
        self,
        *,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[ListingsListOrderTypesItem]:
        """List order types

        Lists the marketplace's order types, which define how a listing is ordered. Use an order type's `id` as `order_type_id`, or its `url_token` as `order_type_url_token`, when you create or update a listing.
        """
        response = self._caller.call(
            _op.Call(
                operation="listListingOrderTypes",
                method="GET",
                path="/listings/order_types",
                auth="required",
                query={"page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_builtins.list[ListingsListOrderTypesItem]', _op.field(response, "orderTypes"))

    def update(
        self,
        id: int,
        /,
        body: ListingInput,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ListingsUpdateResult:
        """Update listing

        Updates one of your listings. Send only the fields you change. `PUT /listings/{id}` behaves the same. The listing always stays yours, and its homepage placement (decided by the marketplace) is kept. Sending `images` replaces all the current images; sending `order_type_url_token` moves the listing to that order type. An approved listing moved into an order type whose listings the marketplace reviews goes back to its review (`admin_status` `waiting`).

        The fields the marketplace or the platform keeps (moderation, homepage, owner, pre-publication, counters…) are ignored, and so are the records the listing only points to (`category`, `order_type`, `user`): move the listing with `category_id` and `order_type_url_token`.

        Sending `attributes` changes the attributes sent and keeps the others: a required attribute already filled in need not be sent again.

        When the listing cannot be saved, the response still has HTTP status 200, with `success: false`. Two exceptions answer HTTP 422, with nothing saved: an attribute value refused by its attribute, the refused values in `errors`; a field the listing cannot be saved with (a required attribute left empty, for instance), each one in `errors` with its `field`, `code` and `message`. An order type that the listing's category or its seller's group does not allow is refused the same way, with the allowed ones in `order_types`.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateListing",
                method="PATCH",
                path=f"/listings/{_op.segment(id)}",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('ListingsUpdateResult', response)


class PartnersOrders:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def get(self, id: int, /, *, options: _op.RequestOptions | None = None) -> Order:
        """Retrieve order

        Returns one of the orders received by your vendor account.
        """
        response = self._caller.call(
            _op.Call(
                operation="getOrder",
                method="GET",
                path=f"/orders/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('Order', _op.field(response, "order"))

    def list(
        self,
        *,
        id: _builtins.list[str] | None = None,
        status: _builtins.list[str] | None = None,
        cart_id: int | None = None,
        customer_id: int | None = None,
        order_number: str | None = None,
        start_on_date: str | None = None,
        fields: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Order, Pagination]:
        """Get orders

        Returns the orders received by your vendor account, most recent checkout first. Draft orders (carts that were never checked out) are left out unless you ask for them with `status=draft`. Reduce the payload by listing the fields you need in `fields`.
        """
        response = self._caller.call(
            _op.Call(
                operation="getOrders",
                method="GET",
                path="/orders",
                auth="required",
                query={
                    "id": id,
                    "status": status,
                    "cart_id": cart_id,
                    "customer_id": customer_id,
                    "order_number": order_number,
                    "start_on_date": start_on_date,
                    "fields": fields,
                    "page": page,
                    "limit": limit,
                },
            ),
            options,
        )
        return _cast('_op.Page[Order, Pagination]', _op.page(response, "orders"))

    def iterate(
        self,
        *,
        id: _builtins.list[str] | None = None,
        status: _builtins.list[str] | None = None,
        cart_id: int | None = None,
        customer_id: int | None = None,
        order_number: str | None = None,
        start_on_date: str | None = None,
        fields: str | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[Order]:
        """Every item of orders.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                id=id,
                status=status,
                cart_id=cart_id,
                customer_id=customer_id,
                order_number=order_number,
                start_on_date=start_on_date,
                fields=fields,
                page=number,
                limit=100 if limit is None else limit,
                options=options,
            )
        )

    def update(
        self,
        id: int,
        /,
        body: OrdersUpdateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> OrdersUpdateResult:
        """Update an order

        Updates one of the orders received by your vendor account, typically its `status` or `fulfillment_status`. `PUT /orders/{id}` behaves the same. Send the order fields to change, at the top level of the body or wrapped in an `order` object. The order always stays yours. To update order items, send them in `order_items` (or `items`), each with the `id` of an existing item of this order; every item of the list is updated.

        Only these order fields can be changed: `status`, `fulfillment_status`, `tracking_number`, `shipping_carrier`, `refusal_reason`, `external_id`, `note`, `note_attributes`, `tags`, `meta_data`; and on an order item: `status`, `refusal_reason`, `external_id`. Amounts (total, fees, payout, item prices) and every other field are read-only: a request carrying one is refused whole with HTTP status 403, and nothing is written.

        `status` must be one of: `draft`, `pending`, `new`, `accepted`, `shipped`, `service_provided`, `customer_confirmed`, `supplier_confirmed`, `declined`, `completed`, `failed`, `canceled`. `fulfillment_status` must be empty or one of: `started`, `scheduled`, `prepared`, `shipped`, `in_transit`, `available`, `delivered`, `executed`, `canceled`, `error`. Any other value is refused with HTTP status 404.

        When the order cannot be saved, the response still has HTTP status 200, with `success: false`. No notification is sent.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateOrder",
                method="PATCH",
                path=f"/orders/{_op.segment(id)}",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('OrdersUpdateResult', response)


class PartnersShippingRates:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def get(self, id: int, /, *, options: _op.RequestOptions | None = None) -> ShippingRates:
        """Retrieve a shipping rate

        Returns one shipping rate of the marketplace.
        """
        response = self._caller.call(
            _op.Call(
                operation="getShippingRate",
                method="GET",
                path=f"/shipping_rates/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('ShippingRates', _op.field(response, "shipping_rate"))

    def list(
        self,
        *,
        fields: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[ShippingRates, Pagination]:
        """Retrieve a list of shipping rates

        Lists the shipping rates of the marketplace, by display priority. Reduce the payload by listing the fields you need in `fields`.
        """
        response = self._caller.call(
            _op.Call(
                operation="getShippingRates",
                method="GET",
                path="/shipping_rates",
                auth="required",
                query={"fields": fields, "page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_op.Page[ShippingRates, Pagination]', _op.page(response, "shipping_rates"))

    def iterate(
        self,
        *,
        fields: str | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[ShippingRates]:
        """Every item of shipping_rates.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                fields=fields,
                page=number,
                limit=100 if limit is None else limit,
                options=options,
            )
        )


class PartnersStores:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def create(
        self,
        body: StoreInput,
        *,
        options: _op.RequestOptions | None = None,
    ) -> StoreWriteResult:
        """Create a store, or update the one already carrying this code

        Posting a store whose `external_id` already exists UPDATES it. This is what lets you replay your whole store list on a schedule without creating duplicates. `POST /stores/add` is an alias of this endpoint. Only the documented store fields are saved; `opening_hours` and `pickup_hours` each replace that schedule when sent (an empty list clears it) and are left alone when omitted. The store and its hours are saved together or not at all. The response has HTTP status 200 whether the store was saved or refused: check `success`.
        """
        response = self._caller.call(
            _op.Call(
                operation="addStore",
                method="POST",
                path="/stores",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('StoreWriteResult', response)

    def delete(
        self,
        id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> StoresDeleteResult:
        """Delete a store

        Refused while the store still holds listings: move them to another store, or unpublish them, first. The response has HTTP status 200 whether the store was deleted or not: check `success`.
        """
        response = self._caller.call(
            _op.Call(
                operation="deleteStore",
                method="DELETE",
                path=f"/stores/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('StoresDeleteResult', response)

    def get(self, id: int, /, *, options: _op.RequestOptions | None = None) -> Store:
        """Retrieve one store

        Returns one store of the vendor the credential belongs to, wrapped in a `store` key.
        """
        response = self._caller.call(
            _op.Call(
                operation="getStore",
                method="GET",
                path=f"/stores/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('Store', _op.field(response, "store"))

    def list(
        self,
        *,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Store, Pagination]:
        """List your vendor's stores

        Lists the stores of the vendor the credential belongs to, the default store first, then by name. 50 stores per page by default.
        """
        response = self._caller.call(
            _op.Call(
                operation="getStores",
                method="GET",
                path="/stores",
                auth="required",
                query={"page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_op.Page[Store, Pagination]', _op.page(response, "stores"))

    def iterate(
        self,
        *,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[Store]:
        """Every item of stores.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                page=number,
                limit=100 if limit is None else limit,
                options=options,
            )
        )

    def update(
        self,
        id: int,
        /,
        body: StoreInput,
        *,
        options: _op.RequestOptions | None = None,
    ) -> StoreWriteResult:
        """Update a store by its Kreezalid id

        Update a store by its `id`, as returned by GET /stores — this is how a store with no `external_id` is completed, including by giving it one. A store that has an `external_id` can also be updated by POSTing it to /stores. `PUT /stores/{id}` behaves the same. Send only the fields you change. The response has HTTP status 200 whether the store was saved or refused: check `success`.
        """
        response = self._caller.call(
            _op.Call(
                operation="editStore",
                method="PATCH",
                path=f"/stores/{_op.segment(id)}",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('StoreWriteResult', response)
