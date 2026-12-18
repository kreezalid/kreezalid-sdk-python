# Generated from partners-api.yaml. Do not edit.

from __future__ import annotations

from typing import Literal, TypedDict

from .._compat import NotRequired

__all__ = [
    "ListingsDeleteResult",
    "ListingsListAttributesItem",
    "ListingsListAttributesItemOptionsItem",
    "ListingsListCategoriesItem",
    "ListingsListOrderTypesItem",
    "ListingsUpdateResult",
    "OrdersUpdateBody",
    "OrdersUpdateBodyOrderItemsItem",
    "OrdersUpdateResult",
    "StoresDeleteResult",
]


class ListingsDeleteResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]
    """`Listing deleted`, or `Error. No listing deleted.`"""


class ListingsListAttributesItem(TypedDict):
    id: NotRequired[int]

    alias: NotRequired[str]
    """Key to send the attribute's value under."""

    title: NotRequired[str]

    description: NotRequired[str | None]

    input_type: NotRequired[str]
    """How the value is entered, e.g. `select` or `checkbox` (multiple-choice, see `options`), `boolean`, `textarea`."""

    value_type: NotRequired[str | None]

    required: NotRequired[bool]

    unknown_option: NotRequired[Literal["create", "refuse"]]
    """For select and checkbox attributes: what is done with a value that matches none of the options. `create` adds it to the options, `refuse` rejects it."""

    options: NotRequired[list[ListingsListAttributesItemOptionsItem]]
    """Choices of a multiple-choice attribute (empty otherwise)."""


class ListingsListAttributesItemOptionsItem(TypedDict):
    id: NotRequired[int]

    alias: NotRequired[str | None]

    title: NotRequired[str]

    attribute_id: NotRequired[int]


class ListingsListCategoriesItem(TypedDict):
    id: NotRequired[int]

    title: NotRequired[str]

    page_title: NotRequired[str | None]
    """Title of the category page."""

    description: NotRequired[str | None]

    slug: NotRequired[str]

    listing_count: NotRequired[int]
    """Number of listings in the category."""


class ListingsListOrderTypesItem(TypedDict):
    id: NotRequired[int]

    url_token: NotRequired[str]
    """Token to send as `order_type_url_token`."""

    title: NotRequired[str]

    transaction_type: NotRequired[str]
    """Kind of transaction this order type handles."""


class ListingsUpdateResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]
    """`Listing has been updated`, or `Error. No updates were made.`"""


class OrdersUpdateBody(TypedDict):
    status: NotRequired[str]

    fulfillment_status: NotRequired[str | None]

    order_items: NotRequired[list[OrdersUpdateBodyOrderItemsItem]]
    """Order items to update, each identified by its `id`; only `status`, `refusal_reason` and `external_id` can be changed."""


class OrdersUpdateBodyOrderItemsItem(TypedDict):
    id: int


class OrdersUpdateResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]
    """`Order updated`, or `Error. No update.`"""


class StoresDeleteResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]
    """`Store deleted`, or the reason of the refusal."""
