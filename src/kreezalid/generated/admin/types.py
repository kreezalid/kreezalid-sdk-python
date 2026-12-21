# Generated from admin-api.yaml. Do not edit.

from __future__ import annotations

from typing import Literal, TypedDict

from .._compat import NotRequired
from .models import AttributeValueError, Metafield, ShippingRates

__all__ = [
    "AddOnsUpdateBody",
    "CategoriesCreateBody",
    "CategoriesCreateResult",
    "CheckoutConfirmPreauthorizationBody",
    "CheckoutConfirmPreauthorizationResult",
    "CheckoutRedirectsCreateBody",
    "CollectionModelsDeleteResult",
    "CollectionsCreateBody",
    "CollectionsCreateChildBody",
    "CollectionsDeleteResult",
    "ListingsAddMetafieldsResult",
    "ListingsBulkCreateItem",
    "ListingsCreateResult",
    "ListingsDeleteResult",
    "ListingsListAttributesItem",
    "ListingsListAttributesItemOptionsItem",
    "ListingsListCategoriesItem",
    "ListingsListOrderTypesItem",
    "ListingsListStatusesItem",
    "ListingsReindexResult",
    "ListingsUpdateResult",
    "NotificationsSendBody",
    "NotificationsSendResult",
    "NotificationsSendResultData",
    "NotificationsSendResultDataContent",
    "OrdersAddMetafieldsResult",
    "OrdersCreateBody",
    "OrdersCreateBodyItemsItem",
    "OrdersDeleteResult",
    "OrdersListStatusesItem",
    "OrdersUpdateBody",
    "OrdersUpdateBodyOrderItemsItem",
    "OrdersUpdateResult",
    "PaymentGatewaysCreateExternalAccountBody",
    "PaymentGatewaysCreateExternalAccountBodyTosAcceptance",
    "PaymentGatewaysUpdateExternalAccountBody",
    "PaymentGatewaysUpdateExternalAccountBodyTosAcceptance",
    "ShippingRatesCreateBody",
    "ShippingRatesCreateResult",
    "UsersAddMetafieldsResult",
    "UsersCreateBody",
    "UsersCreateResult",
    "UsersDeleteResult",
    "UsersGetPaymentAccountResult",
    "UsersUpdateBody",
    "UsersUpdateResult",
    "UsersUploadStoreCoverBody",
    "UsersUploadStoreCoverResult",
    "UsersUploadStoreMediaBody",
    "UsersUploadStoreMediaResult",
    "VariantsDeleteResult",
]


class AddOnsUpdateBody(TypedDict):
    title: NotRequired[str]

    description: NotRequired[str]

    price: NotRequired[float]

    listing_id: NotRequired[int]
    """Moves the add-on to another listing"""


class CategoriesCreateBody(TypedDict):
    title: str

    parent_id: NotRequired[int | None]
    """Parent category, to create a sub-category"""

    description: NotRequired[str]

    slug: NotRequired[str]

    external_id: NotRequired[str]
    """Your own reference for the category"""


class CategoriesCreateResult(TypedDict):
    id: NotRequired[int | None]
    """Identifier of the new category, null on failure"""

    success: NotRequired[bool]

    message: NotRequired[object]
    """`Category created`, or the reason of the failure"""


class CheckoutConfirmPreauthorizationBody(TypedDict):
    checkout_entity_type: Literal["cart", "order"]
    """What the customer checked out"""

    checkout_entity_id: str
    """Identifier of the cart or the order"""

    transaction_id: str
    """Identifier of the authorization at your payment provider"""

    tos_acceptance_at: str
    """When the customer accepted your terms, `YYYY-MM-DD HH:MM:SS`"""

    customer_checkout_message: NotRequired[str]
    """Message the customer left at checkout"""

    request: NotRequired[str]
    """Accepted for compatibility; must be a string when sent"""

    response: NotRequired[str]
    """Accepted for compatibility; must be a string when sent"""

    note: NotRequired[str]
    """Accepted for compatibility; must be a string when sent"""


class CheckoutConfirmPreauthorizationResult(TypedDict):
    code: NotRequired[int]

    status: NotRequired[str]

    message: NotRequired[str]

    cart: NotRequired[dict[str, object]]
    """The updated cart, when you sent a cart"""

    order: NotRequired[dict[str, object]]
    """The updated order, when you sent an order"""


class CheckoutRedirectsCreateBody(TypedDict):
    checkout_step: Literal["cart", "shipping"]

    redirect_url: NotRequired[str]

    status: Literal["active", "inactive"]


class CollectionModelsDeleteResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]


class CollectionsCreateBody(TypedDict):
    handle: str
    """Lowercase letters, digits and dashes, or your own code (see above)"""

    title: NotRequired[str]

    metadata: NotRequired[dict[str, object]]
    """Your own data, as an object or a JSON string"""


class CollectionsCreateChildBody(TypedDict):
    handle: str
    """Lowercase letters, digits and dashes, or your own code (see above)"""

    title: NotRequired[str]

    metadata: NotRequired[dict[str, object]]
    """Your own data, as an object or a JSON string"""


class CollectionsDeleteResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]


class ListingsAddMetafieldsResult(TypedDict):
    metafield: NotRequired[list[Metafield]]
    """When you sent one metafield"""

    metafields: NotRequired[list[Metafield]]
    """When you sent an array"""


class ListingsBulkCreateItem(TypedDict):
    id: NotRequired[int | None]
    """Identifier of the new listing, null on failure"""

    success: NotRequired[bool]

    message: NotRequired[str]
    """`Listing created`, or the reason of the failure"""

    errors: NotRequired[list[AttributeValueError]]
    """Only when attribute values refused the listing."""


class ListingsCreateResult(TypedDict):
    id: NotRequired[int | None]
    """Identifier of the new listing, null on failure"""

    success: NotRequired[bool]

    message: NotRequired[str]
    """`Listing created`, or the reason of the failure"""


class ListingsDeleteResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]


class ListingsListAttributesItem(TypedDict):
    id: NotRequired[int]

    alias: NotRequired[str]

    title: NotRequired[str]

    sanitized_title: NotRequired[str | None]
    """Title without markup"""

    description: NotRequired[str | None]

    input_type: NotRequired[str]
    """Kind of input, for example select, checkbox or boolean"""

    value_type: NotRequired[str | None]

    required: NotRequired[bool]

    unknown_option: NotRequired[Literal["create", "refuse"]]
    """For select and checkbox attributes: what is done with a value that matches none of the options. `create` adds it to the options, `refuse` rejects it."""

    options: NotRequired[list[ListingsListAttributesItemOptionsItem]]
    """Possible values, for select and checkbox attributes"""


class ListingsListAttributesItemOptionsItem(TypedDict):
    id: NotRequired[int]

    alias: NotRequired[str | None]

    title: NotRequired[str]

    attribute_id: NotRequired[int]


class ListingsListCategoriesItem(TypedDict):
    id: NotRequired[int]

    title: NotRequired[str]

    page_title: NotRequired[str | None]

    description: NotRequired[str | None]

    slug: NotRequired[str | None]

    listing_count: NotRequired[int | None]
    """Number of listings in the category"""

    url: NotRequired[str | None]
    """Path of the category page on your marketplace"""

    admin_url: NotRequired[str | None]
    """Path of the category in your admin panel"""


class ListingsListOrderTypesItem(TypedDict):
    url_token: NotRequired[str | None]
    """Token identifying the order type, `null` when it has none"""

    title: NotRequired[str]

    transaction_type: NotRequired[str]

    admin_url: NotRequired[str | None]
    """Always null in this list"""


class ListingsListStatusesItem(TypedDict):
    id: NotRequired[int]

    label: NotRequired[str]


class ListingsReindexResult(TypedDict):
    totalListingsToReindex: NotRequired[int]
    """Number of listings in the scope"""

    listingsReindexedCount: NotRequired[int]
    """Number of listings refreshed by this call"""

    duration: NotRequired[float]
    """Processing time, in seconds"""


class ListingsUpdateResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]


class NotificationsSendBody(TypedDict):
    type: Literal["new_order_customer", "new_order_supplier", "order_accepted_customer", "order_canceled_customer", "order_canceled_supplier", "order_shipping_fulfilment", "order_rejected_customer", "order_customer_confirmed"]
    """The notification to send, one per call"""

    object_id: int
    """Identifier of the order"""


class NotificationsSendResult(TypedDict):
    success: NotRequired[bool]

    data: NotRequired[NotificationsSendResultData]


class NotificationsSendResultData(TypedDict):
    id: NotRequired[int]
    """Identifier of the e-mail sent"""

    object_id: NotRequired[int]

    content: NotRequired[NotificationsSendResultDataContent]

    created: NotRequired[str]
    """`YYYY-MM-DD HH:MM:SS`"""

    recipient: NotRequired[str]

    transport: NotRequired[str]

    type: NotRequired[str]
    """Kind of e-mail sent"""


class NotificationsSendResultDataContent(TypedDict):
    subject: NotRequired[str]

    body: NotRequired[str]
    """Body of the e-mail"""


class OrdersAddMetafieldsResult(TypedDict):
    metafield: NotRequired[list[Metafield]]

    metafields: NotRequired[list[Metafield]]


class OrdersCreateBody(TypedDict):
    customer_id: int
    """The buyer: a member of the marketplace (see Users)."""

    items: list[OrdersCreateBodyItemsItem]
    """What was bought. Listings of several sellers make one order per seller."""

    stripe_payment_id: str
    """The Stripe PaymentIntent (`pi_…`) or Charge (`ch_…`) of the payment, on the marketplace's Stripe account."""


class OrdersCreateBodyItemsItem(TypedDict):
    listing_id: int

    quantity: NotRequired[int]


class OrdersDeleteResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]
    """`Order deleted`, `Order not found` or `Order not deleted`"""


class OrdersListStatusesItem(TypedDict):
    const: NotRequired[str]
    """Symbolic name of the status"""

    label: NotRequired[str]
    """The status, as orders carry it"""


class OrdersUpdateBody(TypedDict):
    status: NotRequired[Literal["draft", "pending", "new", "accepted", "service_provided", "shipped", "customer_confirmed", "supplier_confirmed", "declined", "completed", "failed", "canceled"]]

    fulfillment_status: NotRequired[Literal["started", "scheduled", "prepared", "shipped", "in_transit", "available", "delivered", "executed", "canceled", "error"] | None]

    refusal_reason: NotRequired[str]
    """Why the order was declined"""

    tracking_number: NotRequired[str]

    order_items: NotRequired[list[OrdersUpdateBodyOrderItemsItem]]
    """Changes to items of the order, each named by its `id`; `items` is accepted too. Only the last entry of the list is applied, so send one item per request. Items of other orders are ignored."""


class OrdersUpdateBodyOrderItemsItem(TypedDict):
    id: int
    """Identifier of the order item"""

    status: NotRequired[str]

    refusal_reason: NotRequired[str]


class OrdersUpdateResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]
    """`Order updated`, or `Error. No update.` when nothing was saved"""


class PaymentGatewaysCreateExternalAccountBody(TypedDict):
    type: NotRequired[str]
    """`supplier` for a vendor, `customer` for a customer"""

    gateway_id: NotRequired[int]
    """Identifier of the payment gateway (see `GET /payment-gateways`)"""

    external_account_id: NotRequired[str]
    """Identifier of the user's account at the payment provider"""

    properties: NotRequired[dict[str, object]]
    """Your own data about the account"""

    tos_acceptance: NotRequired[PaymentGatewaysCreateExternalAccountBodyTosAcceptance]


class PaymentGatewaysCreateExternalAccountBodyTosAcceptance(TypedDict):
    date: NotRequired[str]

    user_agent: NotRequired[str]

    ip: NotRequired[str]


class PaymentGatewaysUpdateExternalAccountBody(TypedDict):
    type: NotRequired[str]
    """`supplier` for a vendor, `customer` for a customer"""

    gateway_id: NotRequired[int]
    """Identifier of the payment gateway (see `GET /payment-gateways`)"""

    external_account_id: NotRequired[str]
    """Identifier of the user's account at the payment provider"""

    properties: NotRequired[dict[str, object]]
    """Your own data about the account"""

    tos_acceptance: NotRequired[PaymentGatewaysUpdateExternalAccountBodyTosAcceptance]


class PaymentGatewaysUpdateExternalAccountBodyTosAcceptance(TypedDict):
    date: NotRequired[str]

    user_agent: NotRequired[str]

    ip: NotRequired[str]


class ShippingRatesCreateBody(TypedDict):
    title: NotRequired[str]
    """Name shown to customers"""

    description: NotRequired[str]

    cart_info: NotRequired[str]
    """Details shown in the cart, returned as `details_in_cart`"""

    price: NotRequired[float]

    step_price: NotRequired[float]
    """Price added for each additional item"""

    always_selected: NotRequired[bool]

    is_online: NotRequired[bool]

    pickup_delivery: NotRequired[bool]
    """The customer collects the order in person: no shipping address is asked"""

    shipping_fees_paid_out_to_supplier: NotRequired[bool]

    apply_to_all_countries: NotRequired[bool]

    restricted_countries: NotRequired[list[str]]

    carrier_alias: NotRequired[str]

    tracking_number_pattern: NotRequired[str]

    tracking_url: NotRequired[str]

    sort_priority: NotRequired[int]

    external_id: NotRequired[str]


class ShippingRatesCreateResult(TypedDict):
    id: NotRequired[int | None]
    """Identifier of the new rate; null when it was not created"""

    success: NotRequired[bool]

    message: NotRequired[str]

    content: NotRequired[ShippingRates]


class UsersAddMetafieldsResult(TypedDict):
    metafield: NotRequired[list[Metafield]]

    metafields: NotRequired[list[Metafield]]


class UsersCreateBody(TypedDict):
    email: str
    """Must not be used by another user"""

    group_id: int
    """Identifier of an existing group"""

    password: NotRequired[str]
    """If you leave it out on creation, a random password is set: the user then chooses one with the password reset."""

    avatar: NotRequired[str]
    """URL of an image to download and use as the profile image"""

    external_id: NotRequired[str]

    account_type: NotRequired[Literal["individual", "company", "non_profit", "soletrader"]]

    first_name: NotRequired[str]

    last_name: NotRequired[str]

    username: NotRequired[str]

    business_name: NotRequired[str]

    address_line1: NotRequired[str]

    address_line2: NotRequired[str]

    address_city: NotRequired[str]

    address_zipcode: NotRequired[str]

    address_state: NotRequired[str]

    address_country: NotRequired[str]
    """Two-letter country code. Defaults to your marketplace's country on creation."""

    nationality: NotRequired[str]
    """Two-letter country code. Defaults to your marketplace's country on creation."""

    phone_country_code: NotRequired[str]

    phone_number: NotRequired[str]

    lang: NotRequired[str]

    timezone: NotRequired[str]
    """Defaults to your marketplace's time zone on creation."""


class UsersCreateResult(TypedDict):
    id: NotRequired[int | None]
    """Identifier of the new user; null when it was not created"""

    success: NotRequired[bool]

    message: NotRequired[str | dict[str, object]]
    """`User created`, or why the user was not created: `Error. This email already exists in our records.`, `This group is not found.`, or the invalid fields, each with its error messages"""

    content: NotRequired[list[object]]
    """Always empty"""


class UsersDeleteResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]
    """`User deleted` or `No user deleted`"""


class UsersGetPaymentAccountResult(TypedDict):
    psp: NotRequired[str]
    """Name of the payment provider"""

    config_ig: NotRequired[int]
    """Identifier of the payment gateway (see Payment Gateways)"""

    account_id: NotRequired[str]
    """Identifier of the user's account at the payment provider"""

    created: NotRequired[str]


class UsersUpdateBody(TypedDict):
    email: NotRequired[str]
    """Must not be used by another user"""

    group_id: NotRequired[int]
    """Identifier of an existing group"""

    password: NotRequired[str]
    """If you leave it out on creation, a random password is set: the user then chooses one with the password reset."""

    avatar: NotRequired[str]
    """URL of an image to download and use as the profile image"""

    external_id: NotRequired[str]

    account_type: NotRequired[Literal["individual", "company", "non_profit", "soletrader"]]

    first_name: NotRequired[str]

    last_name: NotRequired[str]

    username: NotRequired[str]

    business_name: NotRequired[str]

    address_line1: NotRequired[str]

    address_line2: NotRequired[str]

    address_city: NotRequired[str]

    address_zipcode: NotRequired[str]

    address_state: NotRequired[str]

    address_country: NotRequired[str]
    """Two-letter country code. Defaults to your marketplace's country on creation."""

    nationality: NotRequired[str]
    """Two-letter country code. Defaults to your marketplace's country on creation."""

    phone_country_code: NotRequired[str]

    phone_number: NotRequired[str]

    lang: NotRequired[str]

    timezone: NotRequired[str]
    """Defaults to your marketplace's time zone on creation."""

    active: NotRequired[bool]
    """Enables (true) or disables (false) the account"""


class UsersUpdateResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]
    """`User has been updated`, or `Error. No update made.` when nothing was saved"""


class UsersUploadStoreCoverBody(TypedDict):
    url: str
    """Public URL of the image. It must answer with the HTTP status 200."""


class UsersUploadStoreCoverResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]
    """`Store cover has been updated.`, or why it was not: `Invalid URL. The URL does not return a valid response.`, `Error saving store cover.`, `Error. No creation.` when `url` is missing"""


class UsersUploadStoreMediaBody(TypedDict):
    url: str
    """Public URL of the image. It must answer with the HTTP status 200."""

    position: NotRequired[int]
    """Position of the image in the gallery"""


class UsersUploadStoreMediaResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]
    """`Store media has been added.`, or why it was not: `Invalid URL. The URL does not return a valid response.`, `Error saving store media.`, `Error. No creation.` when `url` is missing"""


class VariantsDeleteResult(TypedDict):
    success: NotRequired[bool]

    message: NotRequired[str]
