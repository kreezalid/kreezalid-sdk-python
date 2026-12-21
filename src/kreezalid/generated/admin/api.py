# Generated from admin-api.yaml. Do not edit.

from __future__ import annotations

import builtins as _builtins
from collections.abc import Iterator as _Iterator
from typing import Literal, cast as _cast

from ..._core import operation as _op
from .models import (
    AddOn,
    Category,
    CheckoutRedirect,
    Collection,
    CollectionInput,
    CollectionModel,
    CollectionModelInput,
    CollectionModelResult,
    Event,
    ExternalAccount,
    Listing,
    ListingInput,
    Metafield,
    Order,
    OrderMessage,
    Pagination,
    PaymentGateway,
    ShippingRates,
    User,
    Variant,
    VariantInput,
)
from .types import (
    AddOnsUpdateBody,
    CategoriesCreateBody,
    CategoriesCreateResult,
    CheckoutConfirmPreauthorizationBody,
    CheckoutConfirmPreauthorizationResult,
    CheckoutRedirectsCreateBody,
    CollectionModelsDeleteResult,
    CollectionsCreateBody,
    CollectionsCreateChildBody,
    CollectionsDeleteResult,
    ListingsAddMetafieldsResult,
    ListingsBulkCreateItem,
    ListingsCreateResult,
    ListingsDeleteResult,
    ListingsListAttributesItem,
    ListingsListCategoriesItem,
    ListingsListOrderTypesItem,
    ListingsListStatusesItem,
    ListingsReindexResult,
    ListingsUpdateResult,
    NotificationsSendBody,
    NotificationsSendResult,
    OrdersAddMetafieldsResult,
    OrdersCreateBody,
    OrdersDeleteResult,
    OrdersListStatusesItem,
    OrdersUpdateBody,
    OrdersUpdateResult,
    PaymentGatewaysCreateExternalAccountBody,
    PaymentGatewaysUpdateExternalAccountBody,
    ShippingRatesCreateBody,
    ShippingRatesCreateResult,
    UsersAddMetafieldsResult,
    UsersCreateBody,
    UsersCreateResult,
    UsersDeleteResult,
    UsersGetPaymentAccountResult,
    UsersUpdateBody,
    UsersUpdateResult,
    UsersUploadStoreCoverBody,
    UsersUploadStoreCoverResult,
    UsersUploadStoreMediaBody,
    UsersUploadStoreMediaResult,
    VariantsDeleteResult,
)

__all__ = [
    "AdminApi",
    "AdminAddOns",
    "AdminCategories",
    "AdminCheckout",
    "AdminCheckoutRedirects",
    "AdminCollectionModels",
    "AdminCollections",
    "AdminEvents",
    "AdminListings",
    "AdminNotifications",
    "AdminOrders",
    "AdminPaymentGateways",
    "AdminShippingRates",
    "AdminUsers",
    "AdminVariants",
]


BASE_PATH = "/api/v1"
"""Where the Admin API answers on a marketplace's address."""

VERSION = "1.0"


class AdminApi:
    """The operations of the Admin API, by group. The client adds the base address and the credentials."""

    def __init__(self, caller: _op.Caller) -> None:
        self.add_ons = AdminAddOns(caller)
        self.categories = AdminCategories(caller)
        self.checkout = AdminCheckout(caller)
        self.checkout_redirects = AdminCheckoutRedirects(caller)
        self.collection_models = AdminCollectionModels(caller)
        self.collections = AdminCollections(caller)
        self.events = AdminEvents(caller)
        self.listings = AdminListings(caller)
        self.notifications = AdminNotifications(caller)
        self.orders = AdminOrders(caller)
        self.payment_gateways = AdminPaymentGateways(caller)
        self.shipping_rates = AdminShippingRates(caller)
        self.users = AdminUsers(caller)
        self.variants = AdminVariants(caller)


class AdminAddOns:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def get(self, id: int, /, *, options: _op.RequestOptions | None = None) -> AddOn:
        """Retrieve add-on

        Returns one add-on.
        """
        response = self._caller.call(
            _op.Call(
                operation="getAddOn",
                method="GET",
                path=f"/add-ons/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('AddOn', _op.field(response, "add_on"))

    def list(
        self,
        id: int,
        /,
        *,
        page: int | None = None,
        limit: int | None = None,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[AddOn]:
        """Get add-ons

        Returns the add-ons of a listing. The list is paginated with `page` and `limit`, without a pagination block in the response. Use `fields` to keep only some fields of each add-on.
        """
        response = self._caller.call(
            _op.Call(
                operation="getAddOns",
                method="GET",
                path=f"/listings/{_op.segment(id)}/add-ons",
                auth="required",
                query={"page": page, "limit": limit, "fields": fields},
            ),
            options,
        )
        return _cast('_builtins.list[AddOn]', _op.field(response, "add_ons"))

    def update(
        self,
        id: int,
        /,
        body: AddOnsUpdateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> AddOn:
        """Update add-on

        Changes the fields you send (`title`, `description`, `price`, `listing_id`) and leaves the others untouched. Returns the updated add-on.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateAddOn",
                method="PATCH",
                path=f"/add-ons/{_op.segment(id)}",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('AddOn', _op.field(response, "add_on"))


class AdminCategories:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def create(
        self,
        body: CategoriesCreateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> CategoriesCreateResult:
        """Create a category

        Creates a listing category. `title` is required. The response always has the HTTP status 200: read `success` to know whether the category was created. On failure, `message` is either a sentence or an object listing the invalid fields.
        """
        response = self._caller.call(
            _op.Call(
                operation="addListingCategory",
                method="POST",
                path="/categories/add",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('CategoriesCreateResult', response)

    def list(
        self,
        *,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Category, Pagination]:
        """List categories

        Same endpoint as Search categories, under the collection path: returns a paginated list of your listing categories, newest first. Any query parameter other than `page` and `limit` is an exact-match filter on the category field of the same name.
        """
        response = self._caller.call(
            _op.Call(
                operation="listCategories",
                method="GET",
                path="/categories",
                auth="required",
                query={"page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_op.Page[Category, Pagination]', _op.page(response, "categories"))

    def iterate(
        self,
        *,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[Category]:
        """Every item of categories.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                page=number,
                limit=100 if limit is None else limit,
                options=options,
            )
        )

    def search(
        self,
        *,
        page: int | None = None,
        limit: int | None = None,
        parent_id: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Category, Pagination]:
        """Search categories

        Returns a paginated list of your listing categories, newest first, filtered by the query parameters you send. Every query parameter other than `page` and `limit` is an exact-match filter on the category field of the same name, for example `?parent_id=4242` or `?title=Shoes`; a name that is not a category field (including `sort` or `fields`) makes the request fail. Each result carries `id`, `title`, `slug`, `url`, `image` and `order_types`; the counters, `image_alt` and `parent_id` are returned as null and `children` as an empty list.
        """
        response = self._caller.call(
            _op.Call(
                operation="searchCategories",
                method="GET",
                path="/categories/search",
                auth="required",
                query={"page": page, "limit": limit, "parent_id": parent_id},
            ),
            options,
        )
        return _cast('_op.Page[Category, Pagination]', _op.page(response, "categories"))

    def iterate_search(
        self,
        *,
        limit: int | None = None,
        parent_id: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[Category]:
        """Every item of categories.search(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.search(
                page=number,
                limit=100 if limit is None else limit,
                parent_id=parent_id,
                options=options,
            )
        )


class AdminCheckout:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def confirm_preauthorization(
        self,
        body: CheckoutConfirmPreauthorizationBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> CheckoutConfirmPreauthorizationResult:
        """Confirm a payment authorization

        Call it once your own checkout has authorized the customer's payment. The orders are placed as the marketplace's own checkout places them: marked as paid by authorization with your active payment gateway, their stock taken, the customer and the vendor notified. The cart is closed, and the checkout is recorded with your transaction identifier. Only a cart that is not closed yet, or an order still in `draft`, can be confirmed.
        """
        response = self._caller.call(
            _op.Call(
                operation="confirmCheckoutPreauthorization",
                method="POST",
                path="/checkout/preauth-success",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('CheckoutConfirmPreauthorizationResult', response)


class AdminCheckoutRedirects:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def create(
        self,
        body: CheckoutRedirectsCreateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> CheckoutRedirect:
        """Create a checkout redirect

        Creates a checkout redirect.
        """
        response = self._caller.call(
            _op.Call(
                operation="createCheckoutRedirect",
                method="POST",
                path="/checkout-redirects",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('CheckoutRedirect', response)

    def delete(self, id: int, /, *, options: _op.RequestOptions | None = None) -> None:
        """Delete a checkout redirect

        Deletes a checkout redirect.
        """
        self._caller.call(
            _op.Call(
                operation="deleteCheckoutRedirect",
                method="DELETE",
                path=f"/checkout-redirects/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )

    def get(self, id: int, /, *, options: _op.RequestOptions | None = None) -> CheckoutRedirect:
        """Retrieve a checkout redirect

        Retrieves a checkout redirect from its unique identifier.
        """
        response = self._caller.call(
            _op.Call(
                operation="getCheckoutRedirect",
                method="GET",
                path=f"/checkout-redirects/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('CheckoutRedirect', response)

    def list(
        self,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[CheckoutRedirect]:
        """List checkout redirects

        Returns all your checkout redirects.
        """
        response = self._caller.call(
            _op.Call(
                operation="listCheckoutRedirects",
                method="GET",
                path="/checkout-redirects",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[CheckoutRedirect]', response)


class AdminCollectionModels:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def create(
        self,
        body: CollectionModelInput,
        *,
        dry_run: bool | None = None,
        options: _op.RequestOptions | None = None,
    ) -> CollectionModelResult:
        """Create a collection model

        Creates the model and one collection per value, at the address its handle_pattern gives. An address a page, a route or another collection holds is never taken: the collection gets the first free `-2`, `-3`…, and its change says what held it (`reason`, `wanted`). With dry_run=1, nothing is written: the answer is what would be done.
        """
        response = self._caller.call(
            _op.Call(
                operation="createCollectionModel",
                method="POST",
                path="/collection-models",
                auth="required",
                body=body,
                query={"dry_run": dry_run},
            ),
            options,
        )
        return _cast('CollectionModelResult', response)

    def delete(
        self,
        handle: str,
        /,
        *,
        by: Literal["handle", "id"] | None = None,
        options: _op.RequestOptions | None = None,
    ) -> CollectionModelsDeleteResult:
        """Delete a collection model

        Its collections stay where they are, online, on their own: each first takes what the model gave it (name, texts, SEO, indexing), so that it shows as before.
        """
        response = self._caller.call(
            _op.Call(
                operation="deleteCollectionModel",
                method="DELETE",
                path=f"/collection-models/{_op.segment(handle)}",
                auth="required",
                query={"by": by},
            ),
            options,
        )
        return _cast('CollectionModelsDeleteResult', response)

    def get(
        self,
        handle: str,
        /,
        *,
        by: Literal["handle", "id"] | None = None,
        options: _op.RequestOptions | None = None,
    ) -> CollectionModel:
        """Get a collection model and its collections

        The model, and its collections in its order (sort_by), as they show: each field a collection leaves unset filled from the model's pattern. `replaced` lists the fields a collection sets itself, an empty one included; `count` how many items it presents.
        """
        response = self._caller.call(
            _op.Call(
                operation="getCollectionModel",
                method="GET",
                path=f"/collection-models/{_op.segment(handle)}",
                auth="required",
                query={"by": by},
            ),
            options,
        )
        return _cast('CollectionModel', response)

    def list(
        self,
        *,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[CollectionModel, Pagination]:
        """List collection models

        The models, 25 a page, each with its collections in short, in the model's order (sort_by).
        """
        response = self._caller.call(
            _op.Call(
                operation="getCollectionModels",
                method="GET",
                path="/collection-models",
                auth="required",
                query={"page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_op.Page[CollectionModel, Pagination]', _op.page(response, "collection_models"))

    def iterate(
        self,
        *,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[CollectionModel]:
        """Every item of collection_models.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                page=number,
                limit=100 if limit is None else limit,
                options=options,
            )
        )

    def update(
        self,
        handle: str,
        /,
        body: CollectionModelInput,
        *,
        by: Literal["handle", "id"] | None = None,
        dry_run: bool | None = None,
        options: _op.RequestOptions | None = None,
    ) -> CollectionModelResult:
        """Update a collection model

        Changes the fields sent, then brings its collections in step: conditions rewritten, new values' collections created, those of values taken out put offline, those of values put back online. `pivot` is the whole criterion: sent, it replaces the previous one, values in their new order. A model keeps its handle, and once it has collections, its type. With dry_run=1, nothing is written.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateCollectionModel",
                method="PATCH",
                path=f"/collection-models/{_op.segment(handle)}",
                auth="required",
                body=body,
                query={"by": by, "dry_run": dry_run},
            ),
            options,
        )
        return _cast('CollectionModelResult', response)


class AdminCollections:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def create(
        self,
        body: CollectionsCreateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> Collection:
        """Create or update collection

        Creates a top-level collection. To create a sub-collection, use `POST /collections/{parent_handle}`. If a collection with this handle already exists under the same parent, its title and metadata are updated instead (metadata only when sent; a storefront collection keeps a name, as with PATCH) and 200 is returned. A handle already used under another parent is refused with 400. A handle that is not lowercase letters, digits and dashes is kept as your own code and a URL-safe handle is derived from it; later calls may use either.
        """
        response = self._caller.call(
            _op.Call(
                operation="createCollection",
                method="POST",
                path="/collections",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('Collection', response)

    def create_child(
        self,
        parent_handle: str,
        /,
        body: CollectionsCreateChildBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> Collection:
        """Create or update a sub-collection

        Creates a sub-collection under an existing collection. If a collection with this handle already exists under the same parent, its title and metadata are updated instead (metadata only when sent; a storefront collection keeps a name, as with PATCH) and 200 is returned. A handle already used under another parent is refused with 400. A handle that is not lowercase letters, digits and dashes is kept as your own code and a URL-safe handle is derived from it; later calls may use either.
        """
        response = self._caller.call(
            _op.Call(
                operation="createSubCollection",
                method="POST",
                path=f"/collections/{_op.segment(parent_handle)}",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('Collection', response)

    def delete(
        self,
        handle: str,
        /,
        *,
        by: Literal["handle", "id"] | None = None,
        options: _op.RequestOptions | None = None,
    ) -> CollectionsDeleteResult:
        """Delete collection

        Delete a collection by its handle
        """
        response = self._caller.call(
            _op.Call(
                operation="deleteCollection",
                method="DELETE",
                path=f"/collections/{_op.segment(handle)}",
                auth="required",
                query={"by": by},
            ),
            options,
        )
        return _cast('CollectionsDeleteResult', response)

    def detach(
        self,
        handle: str,
        /,
        *,
        by: Literal["handle", "id"] | None = None,
        options: _op.RequestOptions | None = None,
    ) -> Collection:
        """Detach a collection from its model

        Takes a collection made by a collection model out of it, for good: its value leaves the model's list of values, so that applying the model again does not make a new collection for it. It keeps the conditions it has and, written into it, every field it took from the model: it shows exactly as before, and from then on its fields and conditions are its own. The model's last value cannot leave it: delete the model instead, and its collections stay online, detached.
        """
        response = self._caller.call(
            _op.Call(
                operation="detachCollection",
                method="POST",
                path=f"/collections/{_op.segment(handle)}/detach",
                auth="required",
                query={"by": by},
            ),
            options,
        )
        return _cast('Collection', response)

    def list(
        self,
        *,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Collection, Pagination]:
        """Get all collections

        Returns your top-level collections, the most recent first, 25 per page by default. Their sub-collections are listed with `GET /collections/{parent_handle}`.
        """
        response = self._caller.call(
            _op.Call(
                operation="getAllCollections",
                method="GET",
                path="/collections",
                auth="required",
                query={"page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_op.Page[Collection, Pagination]', _op.page(response, "collections"))

    def iterate(
        self,
        *,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[Collection]:
        """Every item of collections.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                page=number,
                limit=100 if limit is None else limit,
                options=options,
            )
        )

    def list_children(
        self,
        parent_handle: str,
        /,
        *,
        by: Literal["handle", "id"] | None = None,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Collection, Pagination]:
        """List the sub-collections of a collection

        Returns the sub-collections of a collection, the most recent first, 25 per page by default.
        """
        response = self._caller.call(
            _op.Call(
                operation="listSubCollections",
                method="GET",
                path=f"/collections/{_op.segment(parent_handle)}",
                auth="required",
                query={"by": by, "page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_op.Page[Collection, Pagination]', _op.page(response, "collections"))

    def iterate_children(
        self,
        parent_handle: str,
        /,
        *,
        by: Literal["handle", "id"] | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[Collection]:
        """Every item of collections.list_children(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list_children(
                parent_handle,
                by=by,
                page=number,
                limit=100 if limit is None else limit,
                options=options,
            )
        )

    def list_listings(
        self,
        handle: str,
        /,
        *,
        by: Literal["handle", "id"] | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[dict[str, object]]:
        """Get associated listings

        Get all listings associated with a specific collection or sub-collection
        """
        response = self._caller.call(
            _op.Call(
                operation="getListingsByCollection",
                method="GET",
                path=f"/collections/{_op.segment(handle)}/listings",
                auth="required",
                query={"by": by},
            ),
            options,
        )
        return _cast('_builtins.list[dict[str, object]]', response)

    def update(
        self,
        handle: str,
        /,
        body: CollectionInput,
        *,
        by: Literal["handle", "id"] | None = None,
        options: _op.RequestOptions | None = None,
    ) -> Collection:
        """Update collection

        Updates the fields sent, and only those. Besides the integrator's fields (title, metadata, handle), a collection's page can be written: the storefront switch, texts, SEO, indexing and conditions, checked as the back office checks them. A storefront collection always has a name: sent without one, it takes its page_title, and is refused with neither; a collection without a page may have none. A storefront collection never takes an address a page, a route or another collection holds, and one that changes address redirects from the old one. On a collection made by a model, the conditions and the type are its model's and are refused here; every other inherited field takes null for the model's pattern, an empty string for nothing on purpose, or its own value (never an empty name). The image is uploaded through the back office only.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateCollection",
                method="PATCH",
                path=f"/collections/{_op.segment(handle)}",
                auth="required",
                body=body,
                query={"by": by},
            ),
            options,
        )
        return _cast('Collection', response)


class AdminEvents:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def get(
        self,
        id: int,
        /,
        *,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> Event:
        """Retrieve an event

        Retrieves the details of an existing event from its unique identifier.
        """
        response = self._caller.call(
            _op.Call(
                operation="getEvent",
                method="GET",
                path=f"/events/{_op.segment(id)}",
                auth="required",
                query={"fields": fields},
            ),
            options,
        )
        return _cast('Event', _op.field(response, "event"))

    def list(
        self,
        *,
        limit: int | None = None,
        type: str | None = None,
        object: str | None = None,
        object_id: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[Event]:
        """Retrieve a list of events

        Returns your events, most recent first, 25 per page by default. The query parameters `type`, `status`, `object` and `object_id` keep only the events whose field equals the value given. No other query parameter is supported, `page` included: only the first page can be read.
        """
        response = self._caller.call(
            _op.Call(
                operation="getEvents",
                method="GET",
                path="/events",
                auth="required",
                query={
                    "limit": limit,
                    "type": type,
                    "object": object,
                    "object_id": object_id,
                },
            ),
            options,
        )
        return _cast('_builtins.list[Event]', _op.field(response, "events"))


class AdminListings:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def add_metafields(
        self,
        id: int,
        /,
        body: Metafield | _builtins.list[Metafield],
        *,
        options: _op.RequestOptions | None = None,
    ) -> ListingsAddMetafieldsResult:
        """Add or update listing metafields

        Attaches one metafield, or an array of metafields, to a listing. A metafield with the same `namespace` and `title` as an existing one replaces its value. You can also wrap the body in a `metafield` key. When you send one metafield the response key is `metafield`; when you send an array it is `metafields`. Both hold an array.
        """
        response = self._caller.call(
            _op.Call(
                operation="addMetafieldsToListing",
                method="POST",
                path=f"/listings/{_op.segment(id)}/metafields",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('ListingsAddMetafieldsResult', response)

    def bulk_create(
        self,
        body: _builtins.list[ListingInput],
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[ListingsBulkCreateItem]:
        """Create several listings

        Creates several listings in one call. Send a JSON array of listings; each one follows the rules of Create listing. Required fields: `user_id` (the vendor), `title`, `description`, `price` (not zero) and the category (`category_id`, or `category` with an `id` or the `title` of an existing category). Unless you send them, `status` is published and `admin_status` approved, or draft and blocked when `is_online` is 0; `visibility` defaults to both. When you send `status`, the listing is still created as published. Nested fields can be sent with dotted keys, for example `attributes.color`. Each listing is created on its own: one failure does not stop the others. `responses` holds one result per listing, in the order you sent them. The HTTP status is 200 even when some listings failed; a listing refused for its attribute values carries them in `errors`, as Create listing answers them.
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
        return _cast('_builtins.list[ListingsBulkCreateItem]', _op.field(response, "responses"))

    def create(
        self,
        body: ListingInput,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ListingsCreateResult:
        """Create listing

        Creates a listing. Required fields: `user_id` (the vendor), `title`, `description`, `price` (not zero) and the category (`category_id`, or `category` with an `id` or the `title` of an existing category). Unless you send them, `status` is published and `admin_status` approved, or draft and blocked when `is_online` is 0; `visibility` defaults to both. When you send `status`, the listing is still created as published. Nested fields can be sent with dotted keys, for example `attributes.color`. `POST /listings/add` is accepted too. The response has the HTTP status 200 whether or not the listing was created: read `success`. The exception is an attribute value refused by its attribute: HTTP 422, nothing saved, the refused values in `errors`. An order type that the listing's category or its seller's group does not allow is refused the same way, with the allowed ones in `order_types`. When the marketplace has reached the number of listings its offer includes, the listing is refused with HTTP 403 and `error` `listings_cap_reached`, with the plan (`plan`), the cap (`limit`), the listings counted (`used`) and the help article (`help_url`). When it has reached the number of sellers its offer includes, a listing for a vendor who has none yet is refused the same way, with `error` `sellers_cap_reached` and the sellers counted.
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
        return _cast('ListingsCreateResult', response)

    def delete(
        self,
        id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ListingsDeleteResult:
        """Delete listing

        Deletes a listing and removes it from your marketplace search. The response has the HTTP status 200 whether or not the deletion succeeded: read `success`.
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

        Returns one listing, under the `product` key.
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
        page: int | None = None,
        limit: int | None = None,
        admin_status: str | None = None,
        category_id: str | None = None,
        fields: str | None = None,
        on_homepage: int | None = None,
        order_type_id: str | None = None,
        status: str | None = None,
        user_id: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Listing, Pagination]:
        """Get listings

        Returns a paginated list of your listings, newest first. Listings of deleted, inactive or banned users are left out. Filter the results with the query parameters below, and reduce the payload with `fields`.

        Examples:
        - `/listings?user_id=123&status=published`
        - `/listings?user_id=123&admin_status[]=waiting&admin_status[]=rejected`
        - `/listings?category_id=5,9&fields=id,title,price`

        Without `fields`, every field is returned. With `fields`, only the fields you list are returned (plus `category` when you ask for `attributes`).
        """
        response = self._caller.call(
            _op.Call(
                operation="getListings",
                method="GET",
                path="/listings",
                auth="required",
                query={
                    "page": page,
                    "limit": limit,
                    "admin_status": admin_status,
                    "category_id": category_id,
                    "fields": fields,
                    "on_homepage": on_homepage,
                    "order_type_id": order_type_id,
                    "status": status,
                    "user_id": user_id,
                },
            ),
            options,
        )
        return _cast('_op.Page[Listing, Pagination]', _op.page(response, "listings"))

    def iterate(
        self,
        *,
        limit: int | None = None,
        admin_status: str | None = None,
        category_id: str | None = None,
        fields: str | None = None,
        on_homepage: int | None = None,
        order_type_id: str | None = None,
        status: str | None = None,
        user_id: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[Listing]:
        """Every item of listings.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                page=number,
                limit=100 if limit is None else limit,
                admin_status=admin_status,
                category_id=category_id,
                fields=fields,
                on_homepage=on_homepage,
                order_type_id=order_type_id,
                status=status,
                user_id=user_id,
                options=options,
            )
        )

    def list_attributes(
        self,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[ListingsListAttributesItem]:
        """List listing attributes

        Returns every listing attribute of your marketplace with its options. Use an attribute `alias` as a key of the listing `attributes` field.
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
        """List categories for listings

        Returns the listing categories of your marketplace as a flat list, to pick a `category_id` before you create a listing. The list is paginated with `page` and `limit`, without a pagination block in the response.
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

    def list_metafields(
        self,
        id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[Metafield]:
        """List listing metafields

        Returns the metafields attached to a listing.
        """
        response = self._caller.call(
            _op.Call(
                operation="getMetafieldsRelatedToListing",
                method="GET",
                path=f"/listings/{_op.segment(id)}/metafields",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[Metafield]', _op.field(response, "metafields"))

    def list_order_types(
        self,
        *,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[ListingsListOrderTypesItem]:
        """List order types

        Returns the order types of your marketplace (how a listing is sold or booked). Use a `url_token` as `order_type_url_token` when you create or update a listing. The list is paginated with `page` and `limit`, without a pagination block in the response.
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

    def list_statuses(
        self,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[ListingsListStatusesItem]:
        """List stock statuses

        Returns the stock statuses a listing can have: on sale (1) and sold out (2).
        """
        response = self._caller.call(
            _op.Call(
                operation="listListingStatuses",
                method="GET",
                path="/listings/statuses",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[ListingsListStatusesItem]', _op.field(response, "statuses"))

    def reindex(
        self,
        *,
        scope: str | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> ListingsReindexResult:
        """Refresh listings in search

        Your listings are refreshed in your marketplace search each time they are saved. Use this endpoint only to resynchronise the search with your listings when some of them are missing or outdated in the search results. It processes online listings (published and approved), the least recently refreshed first, at most `limit` per call: call it again until `listingsReindexedCount` reaches `totalListingsToReindex`.
        """
        response = self._caller.call(
            _op.Call(
                operation="reindexListings",
                method="GET",
                path="/listings/reindex",
                auth="required",
                query={"scope": scope, "limit": limit},
            ),
            options,
        )
        return _cast('ListingsReindexResult', _op.field(response, "result"))

    def search(
        self,
        *,
        limit: int | None = None,
        user_id: int | None = None,
        status: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Listing, Pagination]:
        """Search listings by criteria

        Returns a paginated list of your listings, newest first, filtered by the query parameters you send. Every query parameter other than `limit` is an exact-match filter on the listing field of the same name, for example `?user_id=4242&status=published`. A name that is not a listing field makes the request fail, and this includes `page`, `sort` and `fields`: to go through pages or select fields, use Get listings instead.
        """
        response = self._caller.call(
            _op.Call(
                operation="searchListings",
                method="GET",
                path="/listings/search",
                auth="required",
                query={"limit": limit, "user_id": user_id, "status": status},
            ),
            options,
        )
        return _cast('_op.Page[Listing, Pagination]', _op.page(response, "listings"))

    def update(
        self,
        id: int,
        /,
        body: ListingInput,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ListingsUpdateResult:
        """Update listing

        Changes the fields you send and leaves the others untouched. HTML in `description` is converted to plain text. Sending `images` (or `medias`) replaces all the images of the listing, in the order sent. An image sent back as it was read, as an object with its `id`, is kept as it is instead of being downloaded again, and its `alt` text is updated when the object carries one. Sending `variants` replaces the variants of the listing (see the `variants` field). You can change the order type with `order_type_url_token`. Sending `attributes` changes the attributes sent and keeps the others: a required attribute already filled in need not be sent again. The response has the HTTP status 200 whether or not the update succeeded: read `success`. Two exceptions answer HTTP 422, with nothing saved: an attribute value refused by its attribute, the refused values in `errors`; a field the listing cannot be saved with (a required attribute left empty, for instance), each one in `errors` with its `field`, `code` and `message`. An order type that the listing's category or its seller's group does not allow is refused the same way, with the allowed ones in `order_types`.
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


class AdminNotifications:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def send(
        self,
        body: NotificationsSendBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> NotificationsSendResult:
        """Send a notification

        Sends one of the marketplace's e-mails about an order: `new_order_customer` (order confirmation to the customer), `new_order_supplier` (new order to the vendor), `order_accepted_customer`, `order_canceled_customer`, `order_canceled_supplier` (cancellation, to the vendor), `order_rejected_customer`, `order_shipping_fulfilment` (shipment to the customer) and `order_customer_confirmed` (reception confirmed, to the vendor). `object_id` is the order's identifier. Each call sends one e-mail: `type` takes a single value, so telling both the customer and the vendor takes one call per type, for instance `order_canceled_customer` then `order_canceled_supplier` for a cancellation.
        """
        response = self._caller.call(
            _op.Call(
                operation="sendNotification",
                method="POST",
                path="/notifications/send",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('NotificationsSendResult', response)


class AdminOrders:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def add_metafields(
        self,
        id: int,
        /,
        body: Metafield | _builtins.list[Metafield],
        *,
        options: _op.RequestOptions | None = None,
    ) -> OrdersAddMetafieldsResult:
        """Add order's metafields

        Adds one metafield, or several when you send an array of them. A metafield with the same `namespace` and `title` as an existing one of this order replaces its value. The metafield may also be wrapped in a `metafield` key.
        """
        response = self._caller.call(
            _op.Call(
                operation="addOrderMetafields",
                method="POST",
                path=f"/orders/{_op.segment(id)}/metafields",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('OrdersAddMetafieldsResult', response)

    def create(
        self,
        body: OrdersCreateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[Order]:
        """Create orders paid outside the marketplace

        For a checkout made somewhere else (your own shop, Shopify…) and paid with **the marketplace's Stripe account**. Send the buyer, what they bought and the Stripe payment: the orders are built as at checkout (prices, fees, stock, one order per seller), attached to the payment and sent the usual new-order e-mails. From then on they follow the usual workflow: the seller accepts the order and is paid from that payment. The payment is checked with Stripe: it must have succeeded, be captured, be in the listings' currency, cover the orders' total and not already pay another order. Needs Stripe Connect as the marketplace's payment provider.
        """
        response = self._caller.call(
            _op.Call(
                operation="createOrders",
                method="POST",
                path="/orders",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('_builtins.list[Order]', _op.field(response, "orders"))

    def delete(
        self,
        id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> OrdersDeleteResult:
        """Delete an order

        Deletes an order. The answer has the HTTP status 200 even when no order has this identifier: check `success`.
        """
        response = self._caller.call(
            _op.Call(
                operation="deleteOrder",
                method="DELETE",
                path=f"/orders/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('OrdersDeleteResult', response)

    def delete_message(
        self,
        order_id: int,
        message_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> None:
        """Delete an order message

        Deletes one message of an order.
        """
        self._caller.call(
            _op.Call(
                operation="deleteOrderMessage",
                method="DELETE",
                path=f"/orders/{_op.segment(order_id)}/messages/{_op.segment(message_id)}",
                auth="required",
            ),
            options,
        )

    def get(self, id: int, /, *, options: _op.RequestOptions | None = None) -> Order:
        """Retrieve order

        Retrieves an order from its unique identifier, with its items, customer and vendor.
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

    def get_message(
        self,
        order_id: int,
        message_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> OrderMessage:
        """Retrieve an order message

        Retrieves one message of an order.
        """
        response = self._caller.call(
            _op.Call(
                operation="getOrderMessage",
                method="GET",
                path=f"/orders/{_op.segment(order_id)}/messages/{_op.segment(message_id)}",
                auth="required",
            ),
            options,
        )
        return _cast('OrderMessage', response)

    def list(
        self,
        *,
        id: str | None = None,
        status: str | None = None,
        cart_id: str | None = None,
        supplier_id: str | None = None,
        customer_id: str | None = None,
        order_number: str | None = None,
        start_on_date: str | None = None,
        start_on_date_value: str | None = None,
        start_on_date_condition_type: Literal["gt", "gte", "lt", "lte", "eq", "notEq", "like", "notLike", "in", "notIn"] | None = None,
        page: int | None = None,
        limit: int | None = None,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Order, Pagination]:
        """Get orders

        Returns your orders, most recently checked out first, 25 per page by default. Draft orders (abandoned carts) are left out unless you ask for them with `status`.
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
                    "supplier_id": supplier_id,
                    "customer_id": customer_id,
                    "order_number": order_number,
                    "start_on_date": start_on_date,
                    "start_on_date[value]": start_on_date_value,
                    "start_on_date[condition_type]": start_on_date_condition_type,
                    "page": page,
                    "limit": limit,
                    "fields": fields,
                },
            ),
            options,
        )
        return _cast('_op.Page[Order, Pagination]', _op.page(response, "orders"))

    def iterate(
        self,
        *,
        id: str | None = None,
        status: str | None = None,
        cart_id: str | None = None,
        supplier_id: str | None = None,
        customer_id: str | None = None,
        order_number: str | None = None,
        start_on_date: str | None = None,
        start_on_date_value: str | None = None,
        start_on_date_condition_type: Literal["gt", "gte", "lt", "lte", "eq", "notEq", "like", "notLike", "in", "notIn"] | None = None,
        limit: int | None = None,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[Order]:
        """Every item of orders.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                id=id,
                status=status,
                cart_id=cart_id,
                supplier_id=supplier_id,
                customer_id=customer_id,
                order_number=order_number,
                start_on_date=start_on_date,
                start_on_date_value=start_on_date_value,
                start_on_date_condition_type=start_on_date_condition_type,
                page=number,
                limit=100 if limit is None else limit,
                fields=fields,
                options=options,
            )
        )

    def list_metafields(
        self,
        id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[Metafield]:
        """Get order's metafields

        Lists the metafields attached to an order.
        """
        response = self._caller.call(
            _op.Call(
                operation="getOrderMetafields",
                method="GET",
                path=f"/orders/{_op.segment(id)}/metafields",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[Metafield]', _op.field(response, "metafields"))

    def list_statuses(
        self,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[OrdersListStatusesItem]:
        """List order statuses

        Lists the order statuses, so that you know which values `status` takes. Use `label` as the value of `status`.
        """
        response = self._caller.call(
            _op.Call(
                operation="listOrderStatuses",
                method="GET",
                path="/orders/statuses",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[OrdersListStatusesItem]', _op.field(response, "statuses"))

    def update(
        self,
        id: int,
        /,
        body: OrdersUpdateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> OrdersUpdateResult:
        """Update an order

        Updates the fields you send and leaves the others unchanged. You may also send them wrapped in an `order` key. No notification is sent: see Notifications. Check `success` in the response.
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


class AdminPaymentGateways:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def create_external_account(
        self,
        user_id: int,
        /,
        body: PaymentGatewaysCreateExternalAccountBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ExternalAccount:
        """Create an external account for a user

        Links a user to their account at a payment gateway. Fields you do not list here are ignored.
        """
        response = self._caller.call(
            _op.Call(
                operation="getAllExternalAccountsForUser",
                method="POST",
                path=f"/payment-gateways/external-accounts/{_op.segment(user_id)}",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('ExternalAccount', response)

    def delete_external_account(
        self,
        user_id: int,
        account_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> None:
        """Delete an external account

        Deletes one external account of a user.
        """
        self._caller.call(
            _op.Call(
                operation="deleteExternalAccounts",
                method="DELETE",
                path=f"/payment-gateways/external-accounts/{_op.segment(user_id)}/{_op.segment(account_id)}",
                auth="required",
            ),
            options,
        )

    def get(self, id: int, /, *, options: _op.RequestOptions | None = None) -> PaymentGateway:
        """Get payment gateway

        Retrieves a payment gateway from its unique identifier.
        """
        response = self._caller.call(
            _op.Call(
                operation="getPaymentGateway",
                method="GET",
                path=f"/payment-gateways/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('PaymentGateway', response)

    def list(self, *, options: _op.RequestOptions | None = None) -> _builtins.list[PaymentGateway]:
        """Get a list of payment gateways

        Returns all the payment gateways of your marketplace.
        """
        response = self._caller.call(
            _op.Call(
                operation="getPaymentGateways",
                method="GET",
                path="/payment-gateways",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[PaymentGateway]', response)

    def list_external_accounts(
        self,
        user_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[ExternalAccount]:
        """List the external accounts of a user

        Returns the user's accounts at your payment gateways; an empty list when the user has none.
        """
        response = self._caller.call(
            _op.Call(
                operation="getExternalAccounts",
                method="GET",
                path=f"/payment-gateways/external-accounts/{_op.segment(user_id)}",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[ExternalAccount]', response)

    def update_external_account(
        self,
        user_id: int,
        account_id: int,
        /,
        body: PaymentGatewaysUpdateExternalAccountBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ExternalAccount:
        """Update an external account

        Updates the fields you send and leaves the others unchanged. Fields you do not list here are ignored.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateExternalAccounts",
                method="PATCH",
                path=f"/payment-gateways/external-accounts/{_op.segment(user_id)}/{_op.segment(account_id)}",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('ExternalAccount', response)


class AdminShippingRates:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def create(
        self,
        body: ShippingRatesCreateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ShippingRatesCreateResult:
        """Create a shipping rate

        Creates a shipping rate. The answer always has the HTTP status 200: check `success`.
        """
        response = self._caller.call(
            _op.Call(
                operation="createShippingRate",
                method="POST",
                path="/shipping-rates/add",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('ShippingRatesCreateResult', response)

    def get(self, id: int, /, *, options: _op.RequestOptions | None = None) -> ShippingRates:
        """Retrieve a shipping rate

        Retrieves a shipping rate from its unique identifier.
        """
        response = self._caller.call(
            _op.Call(
                operation="getShippingRate",
                method="GET",
                path=f"/shipping-rates/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('ShippingRates', _op.field(response, "shipping_rate"))

    def list(
        self,
        *,
        page: int | None = None,
        limit: int | None = None,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[ShippingRates, Pagination]:
        """Retrieve a list of shipping rates

        Returns your shipping rates in their display order. Pages hold a single rate unless you set `limit`.
        """
        response = self._caller.call(
            _op.Call(
                operation="getShippingRates",
                method="GET",
                path="/shipping-rates",
                auth="required",
                query={"page": page, "limit": limit, "fields": fields},
            ),
            options,
        )
        return _cast('_op.Page[ShippingRates, Pagination]', _op.page(response, "shipping_rates"))

    def iterate(
        self,
        *,
        limit: int | None = None,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[ShippingRates]:
        """Every item of shipping_rates.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                page=number,
                limit=100 if limit is None else limit,
                fields=fields,
                options=options,
            )
        )


class AdminUsers:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def add_metafields(
        self,
        id: int,
        /,
        body: Metafield | _builtins.list[Metafield],
        *,
        options: _op.RequestOptions | None = None,
    ) -> UsersAddMetafieldsResult:
        """Add user's metafields

        Adds one metafield, or several when you send an array of them. A metafield with the same `namespace` and `title` as an existing one of this user replaces its value. The metafield may also be wrapped in a `metafield` key.
        """
        response = self._caller.call(
            _op.Call(
                operation="Add user's metafields",
                method="POST",
                path=f"/users/{_op.segment(id)}/metafields",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('UsersAddMetafieldsResult', response)

    def create(
        self,
        body: UsersCreateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> UsersCreateResult:
        """Add user

        Creates a user in an existing group. The answer always has the HTTP status 200: check `success`. When the user cannot be created, `message` says why: a sentence, or an object listing the invalid fields.
        """
        response = self._caller.call(
            _op.Call(
                operation="addUser",
                method="POST",
                path="/users/add",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('UsersCreateResult', response)

    def delete(self, id: int, /, *, options: _op.RequestOptions | None = None) -> UsersDeleteResult:
        """Delete user

        Deletes a user. Check `success` in the response.
        """
        response = self._caller.call(
            _op.Call(
                operation="deleteUser",
                method="DELETE",
                path=f"/users/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('UsersDeleteResult', response)

    def get(
        self,
        id: int,
        /,
        *,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> User:
        """Retrieve user

        Retrieves a user from its unique identifier.
        """
        response = self._caller.call(
            _op.Call(
                operation="getUser",
                method="GET",
                path=f"/users/{_op.segment(id)}",
                auth="required",
                query={"fields": fields},
            ),
            options,
        )
        return _cast('User', _op.field(response, "user"))

    def get_payment_account(
        self,
        id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> UsersGetPaymentAccountResult | None:
        """Get user payment account

        Returns the most recent account of the user at your active payment gateway, or null when the user has none.
        """
        response = self._caller.call(
            _op.Call(
                operation="getUserPaymentAccount",
                method="GET",
                path=f"/users/{_op.segment(id)}/psp_account",
                auth="required",
            ),
            options,
        )
        return _cast('UsersGetPaymentAccountResult | None', _op.field(response, "psp_account"))

    def list(
        self,
        *,
        group_id: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[User, Pagination]:
        """List all users

        Returns your users, most recent first, 25 per page by default.
        """
        response = self._caller.call(
            _op.Call(
                operation="getUsers",
                method="GET",
                path="/users",
                auth="required",
                query={"group_id": group_id, "page": page, "limit": limit, "fields": fields},
            ),
            options,
        )
        return _cast('_op.Page[User, Pagination]', _op.page(response, "users"))

    def iterate(
        self,
        *,
        group_id: str | None = None,
        limit: int | None = None,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[User]:
        """Every item of users.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                group_id=group_id,
                page=number,
                limit=100 if limit is None else limit,
                fields=fields,
                options=options,
            )
        )

    def list_metafields(
        self,
        id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[Metafield]:
        """Get user's metafields

        Lists the metafields attached to a user.
        """
        response = self._caller.call(
            _op.Call(
                operation="getUserMetafields",
                method="GET",
                path=f"/users/{_op.segment(id)}/metafields",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[Metafield]', _op.field(response, "metafields"))

    def update(
        self,
        id: int,
        /,
        body: UsersUpdateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> UsersUpdateResult:
        """Update user

        Updates the fields you send and leaves the others unchanged. The response says whether the update was saved: check `success`.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateUser",
                method="PUT",
                path=f"/users/{_op.segment(id)}/update",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('UsersUpdateResult', response)

    def upload_store_cover(
        self,
        id: int,
        /,
        body: UsersUploadStoreCoverBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> UsersUploadStoreCoverResult:
        """Set a vendor's store cover

        Downloads the image at `url` and makes it the cover image of the user's store, creating the store if the user has none. Available when the advanced store feature is enabled on your marketplace. Check `success` in the response.
        """
        response = self._caller.call(
            _op.Call(
                operation="uploadUserStoreCover",
                method="POST",
                path=f"/users/{_op.segment(id)}/store_cover",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('UsersUploadStoreCoverResult', response)

    def upload_store_media(
        self,
        id: int,
        /,
        body: UsersUploadStoreMediaBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> UsersUploadStoreMediaResult:
        """Add an image to a vendor's store gallery

        Downloads the image at `url` and adds it to the gallery of the user's store, creating the store if the user has none. Available when the store gallery is enabled on your marketplace. Check `success` in the response.
        """
        response = self._caller.call(
            _op.Call(
                operation="uploadUserStoreMedia",
                method="POST",
                path=f"/users/{_op.segment(id)}/store_media",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('UsersUploadStoreMediaResult', response)


class AdminVariants:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def count(self, id: int, /, *, options: _op.RequestOptions | None = None) -> int:
        """Retrieves a count of listing variants

        Returns the number of variants of a listing (0 when the listing has none or does not exist).
        """
        response = self._caller.call(
            _op.Call(
                operation="countVariants",
                method="GET",
                path=f"/listings/{_op.segment(id)}/variants/count",
                auth="required",
            ),
            options,
        )
        return _cast('int', _op.field(response, "count"))

    def delete(
        self,
        id: int,
        variant_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> VariantsDeleteResult:
        """Delete variant

        Deletes a variant of a listing. The response has the HTTP status 200 whether or not the deletion succeeded: read `success`.
        """
        response = self._caller.call(
            _op.Call(
                operation="deleteVariant",
                method="DELETE",
                path=f"/listings/{_op.segment(id)}/variants/{_op.segment(variant_id)}",
                auth="required",
            ),
            options,
        )
        return _cast('VariantsDeleteResult', response)

    def get(self, id: int, /, *, options: _op.RequestOptions | None = None) -> Variant:
        """Retrieve variant

        Returns one variant.
        """
        response = self._caller.call(
            _op.Call(
                operation="getVariant",
                method="GET",
                path=f"/variants/{_op.segment(id)}",
                auth="required",
            ),
            options,
        )
        return _cast('Variant', _op.field(response, "variant"))

    def list(
        self,
        id: int,
        /,
        *,
        page: int | None = None,
        limit: int | None = None,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[Variant]:
        """Get variants

        Returns the variants of a listing. The list is paginated with `page` and `limit`, without a pagination block in the response. Use `fields` to keep only some fields of each variant.
        """
        response = self._caller.call(
            _op.Call(
                operation="getVariants",
                method="GET",
                path=f"/listings/{_op.segment(id)}/variants",
                auth="required",
                query={"page": page, "limit": limit, "fields": fields},
            ),
            options,
        )
        return _cast('_builtins.list[Variant]', _op.field(response, "variants"))

    def update(
        self,
        id: int,
        /,
        body: VariantInput,
        *,
        options: _op.RequestOptions | None = None,
    ) -> Variant:
        """Update variant

        Changes the fields you send and leaves the others untouched. Returns the updated variant.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateVariant",
                method="PATCH",
                path=f"/variants/{_op.segment(id)}",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('Variant', _op.field(response, "variant"))
