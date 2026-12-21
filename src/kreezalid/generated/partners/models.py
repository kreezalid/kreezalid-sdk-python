# Generated from partners-api.yaml. Do not edit.

from __future__ import annotations

from typing import Literal, TypedDict

from .._compat import NotRequired
from ..shared import (
    AddOn,
    AddOnInput,
    AttributeValueError,
    Group,
    ListingTag,
    OrderAddOn,
    Pagination,
    Payout,
    ShippingRates,
    Shippings,
    User,
    Variant,
    VariantInput,
)

__all__ = [
    "AddOn",
    "AddOnInput",
    "AttributeValueError",
    "Group",
    "ListingTag",
    "OrderAddOn",
    "Pagination",
    "Payout",
    "ShippingRates",
    "Shippings",
    "User",
    "Variant",
    "VariantInput",
    "Category",
    "ErrorResponse",
    "Listing",
    "ListingCategory",
    "ListingMediasItem",
    "ListingShippingMethodsItem",
    "ListingAddress",
    "ListingLogisticCategory",
    "ListingMediaVideosItem",
    "ListingOptionsItemValuesItem",
    "ListingOptionsItem",
    "ListingOrderType",
    "ListingCreateResult",
    "ListingInput",
    "ListingInputCategory",
    "ListingInputMediasItem",
    "ListingInputShippingMethodsItem",
    "ListingInputAddress",
    "ListingInputLogisticCategory",
    "ListingInputMediaVideosItem",
    "ListingInputOptionsItemValuesItem",
    "ListingInputOptionsItem",
    "ListingInputOrderType",
    "Metafield",
    "Order",
    "OrderBillingAddress",
    "OrderCancellationBreakdown",
    "OrderCancellation",
    "OrderItem",
    "OrderItemOptionsItem",
    "OrderItemVariantsItem",
    "OrderItemDownloadableAssetsItem",
    "SmartFees",
    "Store",
    "StorePhone",
    "StoreInput",
    "StoreInputPhone",
    "StoreOpeningHour",
    "StoreWriteResult",
]


class Category(TypedDict):
    id: NotRequired[int]
    """Category's unique identifier"""

    object: NotRequired[str]

    title: NotRequired[str]

    url: NotRequired[str]


class ErrorResponse(TypedDict):
    """Error body returned when the API refuses a request."""

    code: NotRequired[int]
    """HTTP status code, repeated in the body."""

    status: NotRequired[str]

    message: NotRequired[str]

    url: NotRequired[str]
    """The path that was requested."""

    error: NotRequired[str]
    """Stable code of a refusal, for a program; sent with some `403` only. `partners_api_disabled`: the Partners API is not enabled on the marketplace. `seller_not_allowed`: the marketplace does not allow your vendor account on the Partners API."""


class Listing(TypedDict):
    id: NotRequired[int]
    """Listing's unique identifier"""

    object: NotRequired[str]

    admin_status: NotRequired[Literal["waiting", "approved", "rejected", "blocked"]]
    """Admin validation status of the listing. Possible values: waiting (awaiting approval), approved (visible if status also published), rejected (hidden from the marketplace)."""

    attributes: NotRequired[dict[str, object]]
    """Values of the listing attributes, keyed by attribute alias (see `GET /listings/attributes`). When writing: For a `select` or `checkbox` attribute, send option identifiers or option titles (several values as an array, or as one string separated by `##`). A title matches an option whatever its case, accents or extra spaces. A value that matches no option is added to the options, or refused, as the attribute's `unknown_option` says (see `GET /listings/attributes`): a refused value refuses the whole listing, with HTTP 422 and nothing saved. Unknown aliases are ignored. An attribute required in the listing's category must have a value when the listing is created or moves to another category; on any other update, only the required attributes sent are checked. A missing value refuses the listing with HTTP 422, code `_required`."""

    category: NotRequired[ListingCategory | None]
    """Category of the listing."""

    category_id: NotRequired[int]
    """Category's unique identifier"""

    city: NotRequired[str | None]

    country: NotRequired[str | None]

    cover: NotRequired[str | None]
    """URL of the cover image"""

    currency: NotRequired[str]

    date_online: NotRequired[str | None]
    """Date the listing went online"""

    description: NotRequired[str | None]

    external_id: NotRequired[str | None]

    lat: NotRequired[str | None]

    lng: NotRequired[str | None]

    location: NotRequired[str | None]

    min_qty: NotRequired[float | None]

    medias: NotRequired[list[ListingMediasItem] | None]
    """Images attached to the listing, as returned in responses, null when there are none."""

    order_type_id: NotRequired[int]
    """Order type's unique identifier"""

    price: NotRequired[str | None]

    price_unit: NotRequired[str | None]
    """Title of the price unit, for example per night"""

    price_with_currency: NotRequired[str]

    quantity: NotRequired[float | None]
    """Quantity available for sale"""

    quantity_selector: NotRequired[str | None]

    requires_shipping: NotRequired[bool]

    shipping_methods: NotRequired[list[ListingShippingMethodsItem] | None]
    """Shipping methods selected for the listing"""

    slug: NotRequired[str | None]

    state: NotRequired[str | None]

    status: NotRequired[Literal["draft", "published", "archived"]]
    """Public status of the listing. Possible values: draft, published (visible), archived (hidden)."""

    store_id: NotRequired[int | None]
    """The store that holds this listing, by its `id` (as returned by GET /stores). The listing then shows at that store's address, and buyers are told where to collect it. Leave the field out entirely to keep whatever store it already had. To move the listing, send the store it moves TO: a listing already in a store CANNOT be taken out of one by sending an empty value, because attaching replaced its own address and there is none to fall back to — unpublish it instead. A store that is not one of yours is refused. Send either `store_id` or `store_external_id`, not both."""

    store_external_id: NotRequired[str | None]
    """Optional alternative to `store_id`: YOUR OWN code for the store, the `external_id` you gave it. Only usable for a store that has one. Same rules as `store_id`: leave it out to keep the current store, send the code of the store the listing moves to, an empty value cannot take a listing out of its store. Send either `store_id` or `store_external_id`, not both."""

    supplier: NotRequired[User | None]
    """Vendor of the listing. Same value as `owner`, kept for compatibility: read `owner`."""

    supplier_id: NotRequired[int]
    """Supplier's unique identifier"""

    tags: NotRequired[list[ListingTag | int | str]]
    """Tags of the listing (the Listing tags app), in the order of the marketplace's list of tags. Read: one object per tag, offline tags included (`online` is false for them: the marketplace has not accepted them yet, and they are not shown on the storefront); an empty array when the app is off. Write: tag identifiers, tag terms, or the objects as read (their `id` is used); a single value on its own is accepted too. A term matches a tag whatever its case or accents, and so does the former term of a renamed tag; a term that matches no tag creates the tag offline, until the marketplace accepts it. An identifier that matches no tag is ignored. On update, sending `tags` replaces all the tags of the listing, and an empty array removes them; omit the field to leave them untouched."""

    title: str

    url: NotRequired[str]

    variants: NotRequired[list[Variant] | None]
    """Variants of the listing, null when there are none."""

    visibility: NotRequired[Literal["both", "catalog", "search", "none"]]
    """Defines where the listing is displayed. Possible values: both (visible in catalog and search), catalog (only catalog), search (only search results), none (not visible)."""

    weight: NotRequired[str | None]

    add_ons: NotRequired[list[AddOn] | None]
    """Add-ons of the listing, null when there are none"""

    address: NotRequired[ListingAddress]
    """Address of the listing, grouped"""

    audience: NotRequired[Literal["public", "pro", "both"]]
    """Who the listing is shown to: the public space, the pro space, or both"""

    cancellation_policy: NotRequired[dict[str, object] | None]
    """The cancellation terms the vendor set, when the listing's order type lets vendors set them; `null` otherwise"""

    formatted_price: NotRequired[str | None]
    """Price formatted for display, with its currency and price unit; may contain HTML"""

    has_variants: NotRequired[bool]
    """Whether the listing has variants"""

    logistic_category: NotRequired[ListingLogisticCategory | None]
    """Logistic category of the listing"""

    media_videos: NotRequired[list[ListingMediaVideosItem] | None]
    """Videos of the listing, `null` when it has none"""

    metafields: NotRequired[dict[str, object] | None]
    """Metafields of the listing, grouped by namespace then by title"""

    next_date: NotRequired[str | None]
    """Date of the next availability, for listings that have one"""

    options: NotRequired[list[ListingOptionsItem] | None]
    """The options the variants are made of (size, colour…), with their values; `null` without variants"""

    order_type: NotRequired[ListingOrderType]
    """Order type of the listing"""

    original_price: NotRequired[str | None]
    """Price before discount"""

    owner: NotRequired[User]

    owner_hidden: NotRequired[bool]
    """Whether the listing is published anonymously: `owner`, `user` and `supplier` are then a stand-in, without id or link"""

    price_from: NotRequired[float | None]
    """The lowest price over the variants in stock, for a "from" price; the listing's price without variants"""

    properties: NotRequired[dict[str, object] | None]
    """Extra key/value properties of the listing, `null` when it has none"""

    public_price: NotRequired[str | float | None]
    """The public space's price of a listing shown at its trade price in the pro space, when higher; `null` everywhere else"""

    settings: NotRequired[dict[str, object]]
    """Settings the listing inherits from its order type, such as whether payment, shipping or stock are enabled"""

    sku: NotRequired[str | None]

    user: NotRequired[User | None]
    """Vendor of the listing. Same value as `owner`, kept for compatibility: read `owner`."""

    weight_unit: NotRequired[str | None]

    store: NotRequired[dict[str, object]]
    """Shop of the vendor that holds the item. Present only when your marketplace lets vendors manage several shops and the listing is assigned to one."""

    impact: NotRequired[dict[str, object]]
    """Estimated environmental impact of the listing. Present only when your marketplace has the Impact app and the listing has an estimate."""

    valid_until: NotRequired[str]
    """End of validity of the listing, as `YYYY-MM-DD HH:MM:SS`. Present only when set."""


class ListingCategory(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    parent_id: NotRequired[int | None]

    title: NotRequired[str]

    slug: NotRequired[str]

    url: NotRequired[str]


class ListingMediasItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    alt: NotRequired[str | None]

    position: NotRequired[int]

    media_type: NotRequired[str]

    src: NotRequired[str]


class ListingShippingMethodsItem(TypedDict):
    id: NotRequired[int]

    object: NotRequired[str]

    carrier_alias: NotRequired[str | None]

    is_hand_delivery: NotRequired[bool]
    """Whether the buyer collects the item from the vendor"""

    price: NotRequired[str | None]

    sort_priority: NotRequired[float | None]

    step_price: NotRequired[str | None]

    title: NotRequired[str]

    logistic_category_id: NotRequired[int | None]
    """Logistic category of the listing, whose own rates the price and step price are, or `null`"""


class ListingAddress(TypedDict):
    location: NotRequired[str | None]

    city: NotRequired[str | None]

    state: NotRequired[str | None]

    country: NotRequired[str | None]


class ListingLogisticCategory(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    title: NotRequired[str]


class ListingMediaVideosItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    position: NotRequired[int | None]

    media_type: NotRequired[str]

    src: NotRequired[str]

    embed: NotRequired[str | None]


class ListingOptionsItemValuesItem(TypedDict):
    id: NotRequired[int]

    value: NotRequired[str]

    swatch_hex: NotRequired[str | None]


class ListingOptionsItem(TypedDict):
    name: NotRequired[str]

    values: NotRequired[list[ListingOptionsItemValuesItem]]


class ListingOrderType(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    title: NotRequired[str]

    transaction_type: NotRequired[str]

    enable_cart: NotRequired[bool]


class ListingCreateResult(TypedDict):
    """Outcome of a listing creation."""

    id: NotRequired[int | None]
    """ID of the new listing, or null when it was not created."""

    success: NotRequired[bool]
    """Whether the listing was created."""

    message: NotRequired[str | None]
    """`Listing created`, or the reason of the refusal."""

    errors: NotRequired[list[AttributeValueError]]
    """In a bulk creation, only when attribute values refused the listing."""


class ListingInput(TypedDict):
    id: NotRequired[int]
    """Listing's unique identifier"""

    object: NotRequired[str]

    admin_status: NotRequired[Literal["waiting", "approved", "rejected", "blocked"]]
    """Admin validation status of the listing. Possible values: waiting (awaiting approval), approved (visible if status also published), rejected (hidden from the marketplace)."""

    attributes: NotRequired[dict[str, object]]
    """Values of the listing attributes, keyed by attribute alias (see `GET /listings/attributes`). When writing: For a `select` or `checkbox` attribute, send option identifiers or option titles (several values as an array, or as one string separated by `##`). A title matches an option whatever its case, accents or extra spaces. A value that matches no option is added to the options, or refused, as the attribute's `unknown_option` says (see `GET /listings/attributes`): a refused value refuses the whole listing, with HTTP 422 and nothing saved. Unknown aliases are ignored. An attribute required in the listing's category must have a value when the listing is created or moves to another category; on any other update, only the required attributes sent are checked. A missing value refuses the listing with HTTP 422, code `_required`."""

    category: NotRequired[ListingInputCategory | None]
    """Category of the listing."""

    category_id: NotRequired[int]
    """Category's unique identifier"""

    city: NotRequired[str | None]

    country: NotRequired[str | None]

    cover: NotRequired[str | None]
    """URL of the cover image"""

    currency: NotRequired[str]

    date_online: NotRequired[str | None]
    """Date the listing went online"""

    description: NotRequired[str | None]

    external_id: NotRequired[str | None]

    lat: NotRequired[str | float | None]

    lng: NotRequired[str | float | None]

    location: NotRequired[str | None]

    min_qty: NotRequired[float | None]

    medias: NotRequired[list[ListingInputMediasItem] | None]
    """Images attached to the listing, as returned in responses, null when there are none."""

    order_type_id: NotRequired[int]
    """Order type's unique identifier"""

    price: NotRequired[str | float | None]

    price_unit: NotRequired[str | None]
    """Title of the price unit, for example per night"""

    price_with_currency: NotRequired[str]

    quantity: NotRequired[float | None]
    """Quantity available for sale"""

    quantity_selector: NotRequired[str | None]

    requires_shipping: NotRequired[bool]

    shipping_methods: NotRequired[list[ListingInputShippingMethodsItem] | None]
    """Shipping methods selected for the listing"""

    slug: NotRequired[str | None]

    state: NotRequired[str | None]

    status: NotRequired[Literal["draft", "published", "archived"]]
    """Public status of the listing. Possible values: draft, published (visible), archived (hidden)."""

    store_id: NotRequired[int | None]
    """The store that holds this listing, by its `id` (as returned by GET /stores). The listing then shows at that store's address, and buyers are told where to collect it. Leave the field out entirely to keep whatever store it already had. To move the listing, send the store it moves TO: a listing already in a store CANNOT be taken out of one by sending an empty value, because attaching replaced its own address and there is none to fall back to — unpublish it instead. A store that is not one of yours is refused. Send either `store_id` or `store_external_id`, not both."""

    store_external_id: NotRequired[str | None]
    """Optional alternative to `store_id`: YOUR OWN code for the store, the `external_id` you gave it. Only usable for a store that has one. Same rules as `store_id`: leave it out to keep the current store, send the code of the store the listing moves to, an empty value cannot take a listing out of its store. Send either `store_id` or `store_external_id`, not both."""

    supplier: NotRequired[User | None]
    """Vendor of the listing. Same value as `owner`, kept for compatibility: read `owner`."""

    supplier_id: NotRequired[int]
    """Supplier's unique identifier"""

    tags: NotRequired[list[ListingTag | int | str]]
    """Tags of the listing (the Listing tags app), in the order of the marketplace's list of tags. Read: one object per tag, offline tags included (`online` is false for them: the marketplace has not accepted them yet, and they are not shown on the storefront); an empty array when the app is off. Write: tag identifiers, tag terms, or the objects as read (their `id` is used); a single value on its own is accepted too. A term matches a tag whatever its case or accents, and so does the former term of a renamed tag; a term that matches no tag creates the tag offline, until the marketplace accepts it. An identifier that matches no tag is ignored. On update, sending `tags` replaces all the tags of the listing, and an empty array removes them; omit the field to leave them untouched."""

    title: str

    url: NotRequired[str]

    variants: NotRequired[list[VariantInput] | None]
    """Variants of the listing, null when there are none."""

    visibility: NotRequired[Literal["both", "catalog", "search", "none"]]
    """Defines where the listing is displayed. Possible values: both (visible in catalog and search), catalog (only catalog), search (only search results), none (not visible)."""

    weight: NotRequired[str | float | None]

    add_ons: NotRequired[list[AddOnInput] | None]
    """Add-ons of the listing, null when there are none"""

    address: NotRequired[ListingInputAddress]
    """Address of the listing, grouped"""

    audience: NotRequired[Literal["public", "pro", "both"]]
    """Who the listing is shown to: the public space, the pro space, or both"""

    cancellation_policy: NotRequired[dict[str, object] | None]
    """The cancellation terms the vendor set, when the listing's order type lets vendors set them; `null` otherwise"""

    formatted_price: NotRequired[str | None]
    """Price formatted for display, with its currency and price unit; may contain HTML"""

    has_variants: NotRequired[bool]
    """Whether the listing has variants"""

    logistic_category: NotRequired[ListingInputLogisticCategory | None]
    """Logistic category of the listing"""

    media_videos: NotRequired[list[ListingInputMediaVideosItem] | None]
    """Videos of the listing, `null` when it has none"""

    metafields: NotRequired[dict[str, object] | None]
    """Metafields of the listing, grouped by namespace then by title"""

    next_date: NotRequired[str | None]
    """Date of the next availability, for listings that have one"""

    options: NotRequired[list[ListingInputOptionsItem] | None]
    """The options the variants are made of (size, colour…), with their values; `null` without variants"""

    order_type: NotRequired[ListingInputOrderType]
    """Order type of the listing"""

    original_price: NotRequired[str | float | None]
    """Price before discount"""

    owner: NotRequired[User]

    owner_hidden: NotRequired[bool]
    """Whether the listing is published anonymously: `owner`, `user` and `supplier` are then a stand-in, without id or link"""

    price_from: NotRequired[float | None]
    """The lowest price over the variants in stock, for a "from" price; the listing's price without variants"""

    properties: NotRequired[dict[str, object] | None]
    """Extra key/value properties of the listing, `null` when it has none"""

    public_price: NotRequired[str | float | float | None]
    """The public space's price of a listing shown at its trade price in the pro space, when higher; `null` everywhere else"""

    settings: NotRequired[dict[str, object]]
    """Settings the listing inherits from its order type, such as whether payment, shipping or stock are enabled"""

    sku: NotRequired[str | None]

    user: NotRequired[User | None]
    """Vendor of the listing. Same value as `owner`, kept for compatibility: read `owner`."""

    weight_unit: NotRequired[str | None]

    store: NotRequired[dict[str, object]]
    """Shop of the vendor that holds the item. Present only when your marketplace lets vendors manage several shops and the listing is assigned to one."""

    impact: NotRequired[dict[str, object]]
    """Estimated environmental impact of the listing. Present only when your marketplace has the Impact app and the listing has an estimate."""

    valid_until: NotRequired[str]
    """End of validity of the listing, as `YYYY-MM-DD HH:MM:SS`. Present only when set."""


class ListingInputCategory(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    parent_id: NotRequired[int | None]

    title: NotRequired[str]

    slug: NotRequired[str]

    url: NotRequired[str]


class ListingInputMediasItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    alt: NotRequired[str | None]

    position: NotRequired[int]

    media_type: NotRequired[str]

    src: NotRequired[str]


class ListingInputShippingMethodsItem(TypedDict):
    id: NotRequired[int]

    object: NotRequired[str]

    carrier_alias: NotRequired[str | None]

    is_hand_delivery: NotRequired[bool]
    """Whether the buyer collects the item from the vendor"""

    price: NotRequired[str | float | None]

    sort_priority: NotRequired[float | None]

    step_price: NotRequired[str | float | None]

    title: NotRequired[str]

    logistic_category_id: NotRequired[int | None]
    """Logistic category of the listing, whose own rates the price and step price are, or `null`"""


class ListingInputAddress(TypedDict):
    location: NotRequired[str | None]

    city: NotRequired[str | None]

    state: NotRequired[str | None]

    country: NotRequired[str | None]


class ListingInputLogisticCategory(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    title: NotRequired[str]


class ListingInputMediaVideosItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    position: NotRequired[int | None]

    media_type: NotRequired[str]

    src: NotRequired[str]

    embed: NotRequired[str | None]


class ListingInputOptionsItemValuesItem(TypedDict):
    id: NotRequired[int]

    value: NotRequired[str]

    swatch_hex: NotRequired[str | None]


class ListingInputOptionsItem(TypedDict):
    name: NotRequired[str]

    values: NotRequired[list[ListingInputOptionsItemValuesItem]]


class ListingInputOrderType(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    title: NotRequired[str]

    transaction_type: NotRequired[str]

    enable_cart: NotRequired[bool]


class Metafield(TypedDict):
    namespace: NotRequired[str]

    title: NotRequired[str]

    value: NotRequired[str]

    value_type: NotRequired[str]


class Order(TypedDict):
    """A customer's purchase from one vendor."""

    id: NotRequired[int]
    """Order's unique identifier"""

    object: NotRequired[str]

    number: NotRequired[str]
    """Same value as `order_number`"""

    order_number: NotRequired[str]

    amount: NotRequired[str]
    """Total amount of the order"""

    currency: NotRequired[str]

    amount_with_currency: NotRequired[str]
    """Total amount formatted with its currency"""

    net_supplier_amount: NotRequired[float | None]
    """Amount due to the vendor"""

    original_checkout_amount: NotRequired[str | None]
    """Amount of the order when the customer checked out, before any change"""

    status: NotRequired[Literal["draft", "pending", "new", "accepted", "service_provided", "shipped", "customer_confirmed", "supplier_confirmed", "declined", "completed", "failed", "canceled"]]

    refusal_reason: NotRequired[str | None]

    has_declined_items: NotRequired[bool]
    """Whether some items of the order were declined"""

    supplier: NotRequired[User | int]
    """The vendor; only the vendor's identifier when the account no longer exists"""

    customer: NotRequired[User | int]
    """The customer; only the customer's identifier when the account no longer exists"""

    checkout_message: NotRequired[str | None]
    """Message the customer left at checkout"""

    customer_url: NotRequired[str | None]
    """Link to the order on the customer's side of the marketplace, `null` without a token"""

    supplier_url: NotRequired[str | None]
    """Link to the order on the vendor's side of the marketplace, `null` without a token"""

    checkout_at: NotRequired[int | None]
    """Checkout date, as a Unix timestamp; null when the checkout did not complete"""

    acceptance_deadline: NotRequired[int]
    """When the order is cancelled unless the vendor accepts it, as a Unix timestamp. Only present while the order is `new` and has an acceptance deadline."""

    hand_delivery_code: NotRequired[str | None]
    """Code the customer gives the vendor on a hand delivery"""

    requires_shipping: NotRequired[bool]

    psp_capture_funds_at_checkout: NotRequired[bool]
    """Whether the funds were captured at checkout (true), or only authorized then, to be captured later (false)"""

    billing_address: NotRequired[OrderBillingAddress]
    """Billing address; an empty array when the order has none"""

    metafields: NotRequired[dict[str, dict[str, object]] | None]
    """The order's metafields, grouped by namespace then keyed by title: `{"namespace": {"title": "value"}}`; `null` when it has none"""

    store: NotRequired[dict[str, object]]
    """The shop the order is collected from, when all its items come from one shop. Absent otherwise."""

    fulfillment_status: NotRequired[Literal["started", "scheduled", "prepared", "shipped", "in_transit", "available", "delivered", "executed", "canceled", "error"] | None]
    """Where the delivery stands, `null` until the vendor sets it"""

    shippings: NotRequired[Shippings]

    shipping_fees_destination: NotRequired[Literal["platform", "supplier", ""]]
    """Who receives the shipping fees; empty when the order does not require shipping"""

    payout: NotRequired[Payout]

    smart_fees: NotRequired[list[SmartFees]]
    """Fees applied to the order. Absent when there are none."""

    order_items: NotRequired[list[OrderItem]]
    """The items of the order. Absent when it has none."""

    cancellation: NotRequired[OrderCancellation | None]
    """Cancellation policy of a booking, and what cancelling now gives back. `null` when the order type of the order has no cancellation policies."""


class OrderBillingAddress(TypedDict):
    id: NotRequired[int]

    object: NotRequired[str]

    city: NotRequired[str]

    country: NotRequired[str]

    mobile: NotRequired[str]

    name: NotRequired[str]
    """Last name and first name"""

    phone: NotRequired[str]

    postcode: NotRequired[str]

    state: NotRequired[str]

    street: NotRequired[str]

    street_option: NotRequired[str]


class OrderCancellationBreakdown(TypedDict):
    paid: NotRequired[float]
    """What the customer paid for the booking."""

    refunded: NotRequired[float]
    """What went back to the customer."""

    retained: NotRequired[float]
    """What the vendor keeps of the rental price, fees included."""

    handling_fee: NotRequired[float]
    """What the marketplace keeps for handling the cancellation."""

    commission: NotRequired[float]
    """What the marketplace keeps as its commission."""

    seller_receives: NotRequired[float]
    """What reaches the vendor."""

    rule: NotRequired[str | None]
    """Rule that decided the split."""


class OrderCancellation(TypedDict):
    set: NotRequired[bool]
    """Whether the listing has its own cancellation policy. Without one, the customer is refunded in full."""

    accepted: NotRequired[bool | None]
    """Whether cancelling after the vendor confirmed the booking still refunds the customer, under `free_days` and `retention_percent`. `false`: nothing is refunded once confirmed."""

    free_days: NotRequired[int | None]
    """Days before the start of the rental until which cancelling is free."""

    retention_percent: NotRequired[float | None]
    """Share of the rental price the vendor keeps after the free period, in percent."""

    handling_fee_percent: NotRequired[float]
    """Handling fee the marketplace keeps on any cancellation, in percent. `0` when there is none."""

    handling_fee_min: NotRequired[float]
    """Minimum of the handling fee. `0` when there is none."""

    sentences: NotRequired[list[str]]
    """The policy, one sentence per item, in the customer's language."""

    summary: NotRequired[str]
    """`sentences` joined in one paragraph."""

    refund: NotRequired[float | None]
    """Amount refunded: what cancelling now would give back, or what was given back once the booking is canceled."""

    refund_text: NotRequired[str]
    """`refund` formatted with its currency."""

    rule: NotRequired[str | None]
    """Rule that decides the refund."""

    rule_label: NotRequired[str]
    """`rule` in the customer's words."""

    handling_fee: NotRequired[float]
    """Handling fee this cancellation keeps."""

    handling_fee_text: NotRequired[str]
    """`handling_fee` formatted with its currency. Only present when there is a fee."""

    free_until: NotRequired[str]
    """Last day to cancel free of charge."""

    free_until_text: NotRequired[str]
    """`free_until` formatted for display."""

    breakdown: NotRequired[OrderCancellationBreakdown | None]
    """How a canceled booking was split."""

    owner_charge: NotRequired[float]
    """Handling fee held back on the vendor's next payout when the vendor canceled."""

    owner_charge_text: NotRequired[str]
    """`owner_charge` formatted with its currency."""


class OrderItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]
    """Order item's unique identifier"""

    add_ons: NotRequired[list[OrderAddOn] | None]
    """Add-ons chosen by the customer, `null` when there are none"""

    admin_add_ons: NotRequired[list[OrderAddOn] | None]
    """Add-ons set by the marketplace, `null` when there are none"""

    amount: NotRequired[str | None]
    """Total amount of the item, after discount"""

    base_amount: NotRequired[str | float | None]
    """Total amount of the item before the coupon discount: the same string as `amount` without a coupon, a number with one"""

    coupon_type: NotRequired[str | None]
    """Type of the coupon applied to the item, `null` without a coupon"""

    options: NotRequired[list[OrderItemOptionsItem] | None]
    """Options chosen for the item, `null` when there are none"""

    variants: NotRequired[list[OrderItemVariantsItem] | None]
    """Variants ordered, `null` when there are none"""

    currency: NotRequired[str]

    downloadable_assets: NotRequired[list[OrderItemDownloadableAssetsItem] | None]
    """Files delivered with the item, for digital products; `null` when there are none"""

    listing: NotRequired[Listing | None]
    """The listing, without its `supplier`; `null` when the listing is no longer available"""

    listing_id: NotRequired[int | None]
    """Identifier of the listing, `null` once it is deleted"""

    listing_image: NotRequired[str | None]
    """Cover image of the listing"""

    listing_sku: NotRequired[str | None]

    listing_title: NotRequired[str | None]

    listing_unit_price: NotRequired[str | None]

    custom_unit_price: NotRequired[str | None]
    """Unit price charged for this item when it differs from the listing's"""

    listing_weight: NotRequired[str | None]

    qty: NotRequired[float]

    token: NotRequired[str | None]
    """Unique key of the item"""

    properties: NotRequired[dict[str, object] | None]
    """Custom properties of the item, `null` when it has none"""

    status: NotRequired[str]
    """Status of the item; `new` until the vendor handles it"""

    refusal_reason: NotRequired[str | None]
    """Why the vendor declined the item"""

    start_datetime: NotRequired[str]
    """Start of the booking. Present only for bookings."""

    start_datetime_format: NotRequired[Literal["date", "time", "datetime"]]
    """What `start_datetime` holds. Present only when set."""

    end_datetime: NotRequired[str]
    """End of the booking. Present only for bookings."""

    end_datetime_format: NotRequired[Literal["date", "time", "datetime"]]
    """What `end_datetime` holds. Present only when set."""


class OrderItemOptionsItem(TypedDict):
    name: NotRequired[str]

    value: NotRequired[str]


class OrderItemVariantsItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int | None]

    title: NotRequired[str | None]

    qty: NotRequired[str | None]

    unit_weight: NotRequired[str | None]

    total_weight: NotRequired[str | None]

    unit_price: NotRequired[str | None]

    price_unit_label: NotRequired[str | None]

    amount: NotRequired[str | None]

    currency: NotRequired[str | None]


class OrderItemDownloadableAssetsItem(TypedDict):
    object: NotRequired[str]

    title: NotRequired[str]
    """File name"""

    version: NotRequired[str | None]

    download_url: NotRequired[str]

    file_size: NotRequired[int | None]

    file_type: NotRequired[str | None]


class SmartFees(TypedDict):
    fee_target: NotRequired[str]

    rule_title: NotRequired[str]

    fee_amount: NotRequired[str]
    """Amount of the fee, formatted with two decimal places in the marketplace's language"""


class Store(TypedDict):
    """A place one of your vendors operates from."""

    id: NotRequired[int]
    """Kreezalid's identifier for this store, returned by GET /stores. Use it to read, update or delete the store (GET, PATCH, DELETE /stores/{id}) and to attach a listing to it (`store_id`). It is the only way to reach a store that has no `external_id`."""

    object: NotRequired[str]

    external_id: NotRequired[str | None]
    """Optional: YOUR OWN reference for this store, if your system names its stores. Posting a store whose `external_id` already exists UPDATES it instead of creating a second one, so you can replay your whole store list as often as you like. Unique per vendor: two vendors may each use "01". Leave it out for a store you do not track on your side."""

    name: str

    line1: NotRequired[str | None]

    line2: NotRequired[str | None]

    zipcode: NotRequired[str | None]

    city: NotRequired[str | None]

    state: NotRequired[str | None]
    """Top-level subdivision: région in France, state in the US."""

    district: NotRequired[str | None]
    """Second-level subdivision: département in France, county elsewhere."""

    country: NotRequired[str | None]
    """ISO-3166-1 alpha-2. A country name is accepted and converted — `Belgique`, `Belgium`, `Bélgica` and `Belgien` all store `BE` — but send the code: it is what comes back, and what the listings placed at this store will carry."""

    formatted: NotRequired[str | None]
    """The address on one line, as your geocoder returned it. Shown to buyers in preference to the parts above."""

    lat: NotRequired[str | None]
    """Latitude, between -90 and 90, as a decimal string with seven digits after the point. A number is accepted as well. A store with no coordinates never appears on a map and never places a listing."""

    lng: NotRequired[str | None]
    """Longitude, between -180 and 180, written like `lat`."""

    full_address: NotRequired[str]
    """The address on one line: `formatted` when there is one, otherwise the parts above joined, with the country's name. Empty when the store has no address."""

    phone: NotRequired[StorePhone | None]
    """The store's phone, as a country and a number - the shape a phone attribute has. Send `country_iso` (ISO-3166-1 alpha-2) and `phone_number` as typed, national or international; it is checked for that country, and a number carrying its own country code keeps it. Read back, `phone_number` is the national number without its trunk zero, with `e164` (to dial) and `formatted` (to show) beside it. Send null to remove the phone. Free text is refused. A phone stored as text before this field was structured comes back with `formatted` only."""

    is_active: NotRequired[bool]
    """Whether this store is in use. A store holding listings cannot be switched off: move them to another store, or unpublish them, first."""

    is_default: NotRequired[bool]
    """The vendor's main store. At most one per vendor: setting it here clears it from whichever store held it."""

    is_pickup_point: NotRequired[bool]
    """Whether orders can be collected here. Being a collection point and being shown on the public map are two separate roles of the same place. A collection point must say when to collect: `pickup_hours` or `pickup_instructions` - either is enough, `opening_hours` do not count. Checked when a store is created and when a write touches `is_pickup_point`, `pickup_instructions` or `pickup_hours`."""

    pickup_instructions: NotRequired[str | None]
    """Free text about collecting here, in your own words: hours written out ("Monday to Friday, 9am to 4pm") or instructions ("ring at the service entrance"). Shown to buyers below the collection hours, or on its own when there are none."""

    display_in_locator: NotRequired[bool]
    """Whether this store appears on the marketplace's public store map."""

    opening_hours: NotRequired[list[StoreOpeningHour]]
    """When the shop is open. What you send REPLACES the store's opening hours, and leaves its `pickup_hours` alone. A day you do not mention is closed. Leave the field out to keep the opening hours as they are; send an empty array to remove them. Opening hours are never shown to buyers as collection hours."""

    pickup_hours: NotRequired[list[StoreOpeningHour]]
    """When orders can be collected - often narrower than the opening hours. What you send REPLACES the store's collection hours, and leaves its `opening_hours` alone. A day you do not mention has no collection. Leave the field out to keep them as they are; send an empty array to remove them. Shown to buyers on the product page and in the order e-mail, followed by `pickup_instructions`."""

    created: NotRequired[str]

    modified: NotRequired[str]


class StorePhone(TypedDict):
    country_iso: str

    phone_number: str

    e164: NotRequired[str]

    formatted: NotRequired[str]


class StoreInput(TypedDict):
    """A place one of your vendors operates from."""

    id: NotRequired[int]
    """Kreezalid's identifier for this store, returned by GET /stores. Use it to read, update or delete the store (GET, PATCH, DELETE /stores/{id}) and to attach a listing to it (`store_id`). It is the only way to reach a store that has no `external_id`."""

    object: NotRequired[str]

    external_id: NotRequired[str | None]
    """Optional: YOUR OWN reference for this store, if your system names its stores. Posting a store whose `external_id` already exists UPDATES it instead of creating a second one, so you can replay your whole store list as often as you like. Unique per vendor: two vendors may each use "01". Leave it out for a store you do not track on your side."""

    name: str

    line1: NotRequired[str | None]

    line2: NotRequired[str | None]

    zipcode: NotRequired[str | None]

    city: NotRequired[str | None]

    state: NotRequired[str | None]
    """Top-level subdivision: région in France, state in the US."""

    district: NotRequired[str | None]
    """Second-level subdivision: département in France, county elsewhere."""

    country: NotRequired[str | None]
    """ISO-3166-1 alpha-2. A country name is accepted and converted — `Belgique`, `Belgium`, `Bélgica` and `Belgien` all store `BE` — but send the code: it is what comes back, and what the listings placed at this store will carry."""

    formatted: NotRequired[str | None]
    """The address on one line, as your geocoder returned it. Shown to buyers in preference to the parts above."""

    lat: NotRequired[str | float | None]
    """Latitude, between -90 and 90, as a decimal string with seven digits after the point. A number is accepted as well. A store with no coordinates never appears on a map and never places a listing."""

    lng: NotRequired[str | float | None]
    """Longitude, between -180 and 180, written like `lat`."""

    full_address: NotRequired[str]
    """The address on one line: `formatted` when there is one, otherwise the parts above joined, with the country's name. Empty when the store has no address."""

    phone: NotRequired[StoreInputPhone | None]
    """The store's phone, as a country and a number - the shape a phone attribute has. Send `country_iso` (ISO-3166-1 alpha-2) and `phone_number` as typed, national or international; it is checked for that country, and a number carrying its own country code keeps it. Read back, `phone_number` is the national number without its trunk zero, with `e164` (to dial) and `formatted` (to show) beside it. Send null to remove the phone. Free text is refused. A phone stored as text before this field was structured comes back with `formatted` only."""

    is_active: NotRequired[bool]
    """Whether this store is in use. A store holding listings cannot be switched off: move them to another store, or unpublish them, first."""

    is_default: NotRequired[bool]
    """The vendor's main store. At most one per vendor: setting it here clears it from whichever store held it."""

    is_pickup_point: NotRequired[bool]
    """Whether orders can be collected here. Being a collection point and being shown on the public map are two separate roles of the same place. A collection point must say when to collect: `pickup_hours` or `pickup_instructions` - either is enough, `opening_hours` do not count. Checked when a store is created and when a write touches `is_pickup_point`, `pickup_instructions` or `pickup_hours`."""

    pickup_instructions: NotRequired[str | None]
    """Free text about collecting here, in your own words: hours written out ("Monday to Friday, 9am to 4pm") or instructions ("ring at the service entrance"). Shown to buyers below the collection hours, or on its own when there are none."""

    display_in_locator: NotRequired[bool]
    """Whether this store appears on the marketplace's public store map."""

    opening_hours: NotRequired[list[StoreOpeningHour]]
    """When the shop is open. What you send REPLACES the store's opening hours, and leaves its `pickup_hours` alone. A day you do not mention is closed. Leave the field out to keep the opening hours as they are; send an empty array to remove them. Opening hours are never shown to buyers as collection hours."""

    pickup_hours: NotRequired[list[StoreOpeningHour]]
    """When orders can be collected - often narrower than the opening hours. What you send REPLACES the store's collection hours, and leaves its `opening_hours` alone. A day you do not mention has no collection. Leave the field out to keep them as they are; send an empty array to remove them. Shown to buyers on the product page and in the order e-mail, followed by `pickup_instructions`."""

    created: NotRequired[str]

    modified: NotRequired[str]


class StoreInputPhone(TypedDict):
    country_iso: str

    phone_number: str

    e164: NotRequired[str]

    formatted: NotRequired[str]


class StoreOpeningHour(TypedDict):
    """One slot, on one weekday. Which hours it belongs to is said by the list it is sent in -
    a store's `opening_hours` or its `pickup_hours` - not by the slot.

    A lunch break is TWO slots on the same day, not one slot with a hole in it. That is the
    whole reason this is a list rather than a string.
    """

    day: int
    """ISO-8601 weekday: 1 is Monday, 7 is Sunday."""

    start_time: str
    """24-hour clock."""

    end_time: str
    """Must be later than `start_time`."""

    timezone: NotRequired[str | None]
    """IANA name. Null, or left out, means the marketplace's own timezone."""


class StoreWriteResult(TypedDict):
    """Outcome of a store creation or update."""

    id: NotRequired[int | None]
    """ID of the store, or null when nothing was saved."""

    created: NotRequired[bool]
    """Whether this call created the store (false when it updated one)."""

    success: NotRequired[bool]
    """Whether the store was saved."""

    message: NotRequired[str]
    """`Store created`, `Store updated`, or the reason of the refusal (field errors are listed as `field: reason`, separated by ` - `)."""

    content: NotRequired[Store | list[object]]
    """The store as it now stands, or an empty array when nothing was saved."""
