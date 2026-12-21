# Generated from front-api.yaml. Do not edit.

from __future__ import annotations

from typing import Literal, TypedDict

from .._compat import NotRequired
from ..shared import ListingTag, Pagination

__all__ = [
    "ListingTag",
    "Pagination",
    "AuthTokens",
    "Cart",
    "CartCouponDetails",
    "CartShippingRate",
    "CartShippingRateShippingRateAttributes",
    "CatalogFacets",
    "CatalogFacetsCategoriesItem",
    "CatalogFacetsAttributesItemOptionsItem",
    "CatalogFacetsAttributesItem",
    "CatalogFacetsPrice",
    "CatalogFacetsOrderTypesItem",
    "Listing",
    "ListingAddOnsItem",
    "ListingAddress",
    "ListingCategory",
    "ListingLogisticCategory",
    "ListingMediasItem",
    "ListingMediaVideosItem",
    "ListingShippingMethodsItem",
    "ListingGeoloc",
    "ListingOrderType",
    "ListingSettings",
    "CatalogListing",
    "Category",
    "CategoryMeta",
    "CategoryConfigurableAttributesItem",
    "Checkout",
    "CheckoutTermsMarketplace",
    "CheckoutTermsSellersItem",
    "CheckoutTerms",
    "CheckoutPayment",
    "CheckoutPaymentsItem",
    "CheckoutAddress",
    "CheckoutBlocker",
    "ErrorResponse",
    "ErrorResponseOrderTypesItem",
    "FieldError",
    "ListingAsset",
    "ListingAttachment",
    "ListingAttribute",
    "ListingVariant",
    "Order",
    "OrderCancellationBreakdown",
    "OrderCancellation",
    "OrderShippings",
    "OrderPayout",
    "OrderSmartFeesItem",
    "OrderAddress",
    "OrderAttachment",
    "OrderItem",
    "OrderItemOptionsItem",
    "OrderItemVariantsItem",
    "OrderItemDownloadableAssetsItem",
    "OrderItemAddOn",
    "OrderMessage",
    "OrderTransaction",
    "PublicUser",
    "PublicUserGroup",
    "PublicationFee",
    "RelatedListing",
    "Review",
    "User",
    "UserCompany",
    "UserGroup",
    "WishlistItem",
    "WishlistItemListingImageCover",
    "WishlistItemListingCategory",
    "WishlistItemListingPriceUnit",
    "WishlistItemListing",
]


class AuthTokens(TypedDict):
    """An access token and the refresh token that renews it."""

    token: str
    """Access token, sent as `Authorization: Bearer <token>`."""

    refresh_token: str | None
    """Refresh token for `POST /auth/refresh`, valid for 30 days and once. `null` on the few marketplaces that cannot keep refresh tokens: the access token then lasts 30 days."""

    expires_in: int
    """Seconds until the access token expires: 3600, or 2592000 without a refresh token."""


class Cart(TypedDict):
    """A shopping cart and everything in it. A cart holds one order per vendor (several when the vendor's items differ in order type, currency or logistic category); each order holds the items bought from that vendor. Amounts are summed over the cart's orders, in the cart's currency."""

    object: NotRequired[str]
    """Always `Cart`."""

    id: NotRequired[int]

    url_key: NotRequired[str]
    """The cart's key, used in every `/carts/{url_key}` path. Anyone holding the key of a guest cart can read and change it: keep it private to the visitor it was created for."""

    cart_status: NotRequired[str]
    """State of the cart, such as `open`, `checkout_in_progress` or `closed`. A closed cart is answered with `404` by GET /carts/{url_key}."""

    created: NotRequired[str]

    modified: NotRequired[str]

    customer_id: NotRequired[int | None]
    """Id of the member who owns the cart, or `null` for a guest cart."""

    tmp_customer_id: NotRequired[int | None]
    """Identifier of the guest visitor the cart was created for, when it was created without a token."""

    customer: NotRequired[User | None]
    """Public profile of the member who owns the cart, or `null` for a guest cart."""

    order_count: NotRequired[int]
    """Number of orders in the cart."""

    order_item_count: NotRequired[int]
    """Number of item lines in the cart."""

    subtotal_amount: NotRequired[float]
    """Sum of the orders' subtotals."""

    addons_amount: NotRequired[float]
    """Sum of the add-ons selected on the items."""

    service_charge_amount: NotRequired[float]
    """Sum of the service fees charged to the buyer."""

    shipping_amount: NotRequired[float]
    """Sum of the orders' shipping amounts."""

    checkout_amount: NotRequired[float]
    """Amount the buyer pays at checkout, before any coupon."""

    coupon_discount: NotRequired[float]
    """Discount of the coupon applied to the cart, `0` when there is none."""

    applied_coupon_code: NotRequired[str | None]
    """Code of the coupon applied to the cart."""

    has_coupon: NotRequired[bool]
    """Whether a coupon is applied to the cart."""

    total_after_discount: NotRequired[float]
    """`checkout_amount` minus `coupon_discount`."""

    currency: NotRequired[str]
    """Currency of the cart (ISO 4217 code)."""

    orders: NotRequired[list[Order] | None]
    """The cart's orders that hold at least one item, or `null` when the cart is empty. Each order lists its items in `order_items`: use an order's `id` as `{order_id}` and an item's `id` as `{order_item_id}` in the other cart endpoints."""

    coupon_details: NotRequired[CartCouponDetails]
    """Details of the applied coupon. Only present when a coupon is applied to the cart."""


class CartCouponDetails(TypedDict):
    code: NotRequired[str]

    description: NotRequired[str]

    discount_type: NotRequired[str]
    """How the coupon's value applies, as set on the coupon."""

    discount_value: NotRequired[float]
    """Value set on the coupon."""

    total_discount: NotRequired[float]
    """Discount applied to this cart."""

    formatted_discount: NotRequired[str]
    """`total_discount` formatted in the cart's currency."""

    vendors: NotRequired[list[object]]
    """Vendors the coupon applies to, as shown to buyers."""


class CartShippingRate(TypedDict):
    """A shipping option the buyer can choose for one order of a cart, with what it costs for that order. When a custom shipping amount was forced on the order, every amount is `null`: the order keeps the forced amount whatever option is chosen."""

    id: NotRequired[int]
    """For `ShippingRate` and `CustomShippingRate`, the id of the shipping method: send it as `shipping_method_id` to PATCH /carts/{url_key}/orders/{order_id}/shipping-method. For `LogisticCategoriesShippingRate` and `CustomLogisticCategoriesShippingRate`, the id of the rate of the order's logistic category for that shipping method, which is not a shipping method id."""

    object: NotRequired[Literal["ShippingRate", "CustomShippingRate", "LogisticCategoriesShippingRate", "CustomLogisticCategoriesShippingRate"]]
    """`ShippingRate`: the shipping method's own price. `LogisticCategoriesShippingRate`: the price set for the order's logistic category. The `Custom` variants are returned instead when a custom shipping amount was forced on the order."""

    title: NotRequired[str]
    """Name of the shipping method."""

    description: NotRequired[str | None]
    """Description of the shipping method."""

    shipping_amount: NotRequired[float | None]
    """Shipping amount for this order: the initial price, plus the additional-item price for each unit after the first. `0` when the order reaches the free-shipping threshold. `null` when a custom shipping amount was forced on the order."""

    currency: NotRequired[str]
    """Currency of the marketplace (ISO 4217 code)."""

    free_shipping: NotRequired[bool | None]
    """Whether the order ships for free with this option. Only set for logistic-category rates; `null` otherwise."""

    shipping_rate_attributes: NotRequired[CartShippingRateShippingRateAttributes]
    """How `shipping_amount` is computed. Every value is `null` when a custom shipping amount was forced on the order."""


class CartShippingRateShippingRateAttributes(TypedDict):
    initial_price: NotRequired[float | None]
    """Price for the first unit."""

    additionnal_item_step_price: NotRequired[float | None]
    """Price added for each unit after the first (the field name is spelled this way)."""

    free_shipping_threshold: NotRequired[float | None]
    """Order amount from which shipping is free. Only set for logistic-category rates that have one; `null` otherwise."""


class CatalogFacets(TypedDict):
    """What the listings found offer to filter on, with their counts, as the storefront's filter sidebar shows them. Each count leaves out the facet's own criterion, so picking a second option shows what it adds."""

    categories: NotRequired[list[CatalogFacetsCategoriesItem]]
    """Sub-categories of the category searched (all filter categories without one) that hold listings found."""

    attributes: NotRequired[list[CatalogFacetsAttributesItem]]
    """The marketplace's filter attributes. `list`: options to pick, with `options`. `range`: bounds, with `min` and `max` found and the bounds asked for. `toggle`: yes or no, with the count of each."""

    price: NotRequired[CatalogFacetsPrice | None]
    """The lowest and highest prices found, the price criterion left out; `null` when the listings found share one price or have none."""

    order_types: NotRequired[list[CatalogFacetsOrderTypesItem]]
    """Where the marketplace separates the kinds of offer of a category (sale and rental, say): one entry per kind, with its count. Empty everywhere else."""


class CatalogFacetsCategoriesItem(TypedDict):
    id: NotRequired[int]

    title: NotRequired[str]

    count: NotRequired[int]


class CatalogFacetsAttributesItemOptionsItem(TypedDict):
    id: NotRequired[int]

    title: NotRequired[str]

    slug: NotRequired[str]

    count: NotRequired[int]

    selected: NotRequired[bool]


class CatalogFacetsAttributesItem(TypedDict):
    alias: str

    type: Literal["list", "range", "toggle"]

    title: str

    options: NotRequired[list[CatalogFacetsAttributesItemOptionsItem]]
    """For a `list`."""

    unit: NotRequired[Literal["number", "price"]]
    """For a `range`."""

    min: NotRequired[float]
    """For a `range`: the lowest value found."""

    max: NotRequired[float]
    """For a `range`: the highest value found."""

    selected_min: NotRequired[float | None]
    """For a `range`."""

    selected_max: NotRequired[float | None]
    """For a `range`."""

    yes_count: NotRequired[int]
    """For a `toggle`."""

    no_count: NotRequired[int]
    """For a `toggle`."""

    selected: NotRequired[bool | None]
    """For a `toggle`: the answer asked for, `null` for either."""


class CatalogFacetsPrice(TypedDict):
    min: NotRequired[float]

    max: NotRequired[float]


class CatalogFacetsOrderTypesItem(TypedDict):
    id: NotRequired[int]

    title: NotRequired[str]

    slug: NotRequired[str]

    count: NotRequired[int]

    selected: NotRequired[bool]


class Listing(TypedDict):
    """A listing (product, service or offer) of the marketplace."""

    object: NotRequired[str]

    id: NotRequired[int]
    """Unique identifier of the listing."""

    add_ons: NotRequired[list[ListingAddOnsItem] | None]
    """Options a buyer can add to the listing. `null` when the listing has none."""

    address: NotRequired[ListingAddress]
    """Address of the listing, also given as separate top-level fields."""

    admin_status: NotRequired[Literal["waiting", "approved", "rejected", "blocked"]]
    """Moderation status set by the marketplace: waiting (awaiting approval), approved, rejected or blocked. A listing is visible to buyers only when it is approved and published."""

    attributes: NotRequired[dict[str, object] | None]
    """Values of the listing attributes, keyed by attribute alias (see `GET /listings/attributes`). An attribute required in the listing's category must have a value when the listing is created or moves to another category; on any other update, only the required attributes sent are checked. A missing value refuses the listing with HTTP 422, code `_required`."""

    category: NotRequired[ListingCategory | None]
    """Category of the listing. Only `object` and `id` are always present."""

    city: NotRequired[str | None]

    country: NotRequired[str | None]

    cover: NotRequired[str]
    """URL of the cover image: the first image of the listing (or the vendor's avatar when the listing type is set up that way), or a default placeholder image."""

    currency: NotRequired[str | None]

    date_online: NotRequired[str | None]
    """Date the listing went online, as `YYYY-MM-DD HH:MM:SS`."""

    description: NotRequired[str | None]
    """Description of the listing, as plain text."""

    external_id: NotRequired[str | None]
    """Your own reference for the listing."""

    formatted_price: NotRequired[str]
    """Price ready for display, with currency and price unit. May contain HTML markup. When the price is zero, the free label of the listing type (or `Free`)."""

    lat: NotRequired[str | None]

    lng: NotRequired[str | None]

    location: NotRequired[str | None]

    logistic_category: NotRequired[ListingLogisticCategory | None]
    """Logistic category of the listing, used to compute shipping rates."""

    min_qty: NotRequired[int | None]
    """Minimum quantity a buyer must order."""

    medias: NotRequired[list[ListingMediasItem] | None]
    """Images of the listing, in display order. `null` when the listing has none."""

    media_videos: NotRequired[list[ListingMediaVideosItem] | None]
    """Videos of the listing. `null` when the listing has none."""

    metafields: NotRequired[dict[str, object] | None]
    """Custom data attached to the listing, grouped by namespace then by key."""

    original_price: NotRequired[str | None]
    """Price before discount."""

    price: NotRequired[str | None]
    """Price of the listing. When the listing has variants, the lowest variant price."""

    price_unit: NotRequired[str | None]
    """Title of the price unit (for example `night`), or `null`."""

    price_with_currency: NotRequired[str]
    """Price with its currency, or the free label when the price is zero."""

    properties: NotRequired[dict[str, object] | None]
    """Extra key/value properties of the listing, `null` when it has none."""

    audience: NotRequired[Literal["public", "pro", "both"]]
    """Who the listing is shown to: the public space, the pro space, or both."""

    cancellation_policy: NotRequired[dict[str, object] | None]
    """The cancellation terms the seller set, when the listing's order type lets sellers set them; `null` otherwise."""

    has_variants: NotRequired[bool]
    """Whether the listing has variants."""

    options: NotRequired[list[dict[str, object]] | None]
    """The variant options a buyer picks from (size, colour…), with their values; `null` without variants."""

    price_from: NotRequired[float | None]
    """The lowest price over the variants in stock, for a "from" price; the listing's price without variants."""

    public_price: NotRequired[str | float | None]
    """The public space's price of a listing shown at its trade price in the pro space, when higher; `null` everywhere else."""

    owner_hidden: NotRequired[bool]
    """Whether the listing is published anonymously: `owner`, `user` and `supplier` are then a stand-in, without id or link."""

    status: NotRequired[Literal["draft", "published", "archived"]]
    """Publication status chosen by the vendor."""

    quantity: NotRequired[int | None]
    """Stock."""

    quantity_selector: NotRequired[str | None]
    """How the buyer picks the quantity."""

    requires_shipping: NotRequired[bool | None]
    """Whether the listing must be shipped."""

    sku: NotRequired[str | None]

    state: NotRequired[str | None]

    shipping_methods: NotRequired[list[ListingShippingMethodsItem] | None]
    """Shipping methods selected for the listing."""

    slug: NotRequired[str | None]

    tags: NotRequired[list[ListingTag]]
    """Online tags of the listing (the Listing tags app), in the order of the marketplace's list of tags; an empty array when the app is off. Offline tags are not shown on the storefront, so they are left out."""

    title: NotRequired[str]

    url: NotRequired[str]
    """Public URL of the listing page."""

    variants: NotRequired[list[ListingVariant] | None]
    """Variants of the listing. `null` when it has none."""

    visibility: NotRequired[Literal["both", "catalog", "search", "none"]]
    """Where the listing is shown: both (catalog and search), catalog, search, or none."""

    weight: NotRequired[str | None]

    weight_unit: NotRequired[str | None]

    _geoloc: NotRequired[ListingGeoloc]
    """Coordinates of the listing."""

    owner: NotRequired[User]
    """Public profile of the vendor. Present only when the vendor is known."""

    user: NotRequired[User | None]
    """Same value as `owner`, kept for compatibility. `null` when the vendor is unknown."""

    supplier: NotRequired[User | None]
    """Same value as `owner`, kept for compatibility. `null` when the vendor is unknown."""

    store: NotRequired[dict[str, object]]
    """Shop of the vendor that holds the item. Present only when your marketplace lets vendors manage several shops and the listing is assigned to one."""

    valid_until: NotRequired[str | None]
    """End of validity of the listing, as `YYYY-MM-DD HH:MM:SS`. Present only when set."""

    next_date: NotRequired[str | None]
    """Next available date of the listing, or `null`."""

    order_type: NotRequired[ListingOrderType]
    """Listing type of the listing. Present only when the listing has one."""

    settings: NotRequired[ListingSettings]
    """Settings inherited from the listing type (which fields are enabled, whether listings need approval, button label…). Present only when the listing has a listing type."""


class ListingAddOnsItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    listing_id: NotRequired[int]

    price: NotRequired[str]

    description: NotRequired[str | None]

    title: NotRequired[str]


class ListingAddress(TypedDict):
    location: NotRequired[str | None]

    city: NotRequired[str | None]

    state: NotRequired[str | None]

    country: NotRequired[str | None]


class ListingCategory(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    parent_id: NotRequired[int | None]

    title: NotRequired[str]

    slug: NotRequired[str]

    url: NotRequired[str]


class ListingLogisticCategory(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    title: NotRequired[str]


class ListingMediasItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    alt: NotRequired[str | None]

    position: NotRequired[int]

    media_type: NotRequired[str]

    src: NotRequired[str]


class ListingMediaVideosItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    position: NotRequired[int]

    media_type: NotRequired[str]

    src: NotRequired[str]

    embed: NotRequired[str | None]


class ListingShippingMethodsItem(TypedDict):
    id: NotRequired[int]

    object: NotRequired[str]

    carrier_alias: NotRequired[str | None]

    is_hand_delivery: NotRequired[bool]
    """Whether the buyer collects the item in person."""

    price: NotRequired[str]

    sort_priority: NotRequired[int]

    step_price: NotRequired[str]
    """Price added for each extra item."""

    title: NotRequired[str]

    logistic_category_id: NotRequired[int | None]


class ListingGeoloc(TypedDict):
    lat: NotRequired[str | None]

    lng: NotRequired[str | None]


class ListingOrderType(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    title: NotRequired[str]

    transaction_type: NotRequired[str | None]

    enable_cart: NotRequired[bool]


class ListingSettings(TypedDict):
    booking_type: NotRequired[str | None]

    calendar_enabled: NotRequired[bool]

    contact_supplier_enabled: NotRequired[bool]

    contact_supplier_label: NotRequired[str | None]

    display_map: NotRequired[bool]

    display_on_homepage: NotRequired[bool]

    free_label: NotRequired[str | None]

    listings_needs_approval: NotRequired[bool]

    listings_approval_email: NotRequired[str | None]
    """Always `null`: the address the marketplace's moderation notices go to is not returned."""

    listings_always_accessible_via_url: NotRequired[bool]

    listings_editable_offline: NotRequired[bool]

    live_preview_active: NotRequired[bool]

    live_preview_label: NotRequired[str | None]

    max_image_number: NotRequired[int | None]

    min_qty_enabled: NotRequired[bool]

    order_btn_text: NotRequired[str | None]

    original_price_enabled: NotRequired[bool]

    payment_enabled: NotRequired[bool]

    price_enabled: NotRequired[bool]

    requires_billing: NotRequired[bool]

    shipping_enabled: NotRequired[bool]

    sku_enabled: NotRequired[bool]

    stock_enabled: NotRequired[bool]

    digital_assets_enabled: NotRequired[bool]

    upload_images_enabled: NotRequired[bool]

    use_supplier_avatar_as_listing_cover: NotRequired[bool]

    weight_enabled: NotRequired[bool]


class CatalogListing(Listing):
    """A listing of the catalogue: the fields of a `Listing`, where `owner`, `user` and `supplier` are the vendor's public profile (a `PublicUser`, or a stand-in without id or link for an anonymous listing), and `metafields` and `external_id` are `null`. In a list, the variants, add-ons, videos and shipping methods are not read: get the listing for them."""

    sponsored: NotRequired[bool]
    """In a list: whether the listing is put first by a sponsored placement. Always `false` on a listing read alone."""


class Category(TypedDict):
    """A listing category, with its sub-categories nested in `children`. Texts are translated into the requested `locale` when the marketplace provides a translation."""

    object: NotRequired[str]
    """A listing category, as the Front API returns it."""

    id: NotRequired[int]
    """Unique identifier of the category."""

    title: NotRequired[str | None]

    slug: NotRequired[str | None]

    url: NotRequired[str | None]
    """Path of the category page on the marketplace, relative to its domain. `null` when the category has no slug."""

    parent_id: NotRequired[int | None]
    """Identifier of the parent category; `0` or `null` for a top-level category. Not returned for the entries of `children`."""

    product_count: NotRequired[int | None]
    """Number of listings in the category."""

    child_count: NotRequired[int | None]
    """Number of sub-categories."""

    image: NotRequired[str | None]
    """Image of the category."""

    image_alt: NotRequired[str | None]
    """Alternative text of the image."""

    description: NotRequired[str | None]
    """Short description. Only returned by `GET /categories/{id}`, for the requested category."""

    description_long: NotRequired[str | None]
    """Long description. Only returned by `GET /categories/{id}`, for the requested category."""

    meta: NotRequired[CategoryMeta]
    """Search-engine title and description of the category page. Only returned by `GET /categories/{id}`, for the requested category, when one of them is set."""

    is_featured: NotRequired[bool]
    """Whether the marketplace features the category. Sent on a few marketplaces only."""

    metafields: NotRequired[dict[str, dict[str, object]] | None]
    """Custom data attached to the category, grouped by namespace then keyed by title; `null` when it has none. Sent on a few marketplaces only."""

    configurable_attributes: NotRequired[list[CategoryConfigurableAttributesItem]]
    """The attributes of the category a buyer picks a value of, with their values keyed by option identifier. Sent on a few marketplaces only, when the category has some."""

    children: NotRequired[list[Category]]
    """Sub-categories, each with its own `children`. Their entries carry `object`, `id`, `title`, `slug`, `url`, `product_count`, `child_count`, `image`, `image_alt` and `children`."""


class CategoryMeta(TypedDict):
    title: NotRequired[str]

    description: NotRequired[str]


class CategoryConfigurableAttributesItem(TypedDict):
    id: NotRequired[int]

    alias: NotRequired[str]

    title: NotRequired[str]

    input_type: NotRequired[str]

    value_type: NotRequired[str | None]

    required: NotRequired[bool]

    values: NotRequired[dict[str, str]]


class Checkout(TypedDict):
    """Where the payment of a cart stands. Which fields are set depends on `status`."""

    status: Literal["ready", "blocked", "requires_payment_method", "requires_action", "placed"]
    """`ready`: the cart can be paid (GET). `blocked`: `blockers` says what stops it (GET). `requires_payment_method`: collect the card with Stripe.js using `payment.setup_intent_client_secret`, then call POST /carts/{url_key}/checkout/confirm. `requires_action`: the bank asks for 3-D Secure; run `stripe.handleNextAction()` with each `client_secret` of `payments`, then call the confirmation again without `payment_method`. `placed`: every order of the cart is placed; the cart is closed."""

    url_key: NotRequired[str]
    """The cart's key."""

    amount_due: NotRequired[float]
    """What the buyer pays now, buyer fees included: the sum of the orders that have something to pay. Read from the orders by the server, never sent by the client."""

    currency: NotRequired[str]

    orders: NotRequired[list[Order]]
    """The orders: still to be paid (GET, POST /checkout), or placed by this call (`placed`, `requires_action`)."""

    terms: NotRequired[CheckoutTerms]
    """What the buyer accepts before paying: send the answers to POST /carts/{url_key}/checkout."""

    payment: NotRequired[CheckoutPayment | None]
    """How to collect the card; `null` when there is nothing to pay."""

    blockers: NotRequired[list[CheckoutBlocker]]
    """What stops the payment (GET)."""

    payments: NotRequired[list[CheckoutPaymentsItem]]
    """The card holds waiting for 3-D Secure (`requires_action`), one per order."""


class CheckoutTermsMarketplace(TypedDict):
    required: NotRequired[bool]
    """Whether the marketplace's terms of service must be accepted (`accept_terms`)."""

    label: NotRequired[str | None]
    """The marketplace's own text for the checkbox; it may contain HTML links."""


class CheckoutTermsSellersItem(TypedDict):
    seller_id: NotRequired[int]

    seller: NotRequired[str]
    """The seller's public name."""

    url: NotRequired[str]
    """The seller's terms of sale."""


class CheckoutTerms(TypedDict):
    marketplace: NotRequired[CheckoutTermsMarketplace]

    sellers: NotRequired[list[CheckoutTermsSellersItem]]
    """Sellers whose own terms of sale must each be accepted (`accept_seller_terms`)."""


class CheckoutPayment(TypedDict):
    provider: NotRequired[Literal["stripe"]]

    publishable_key: NotRequired[str]
    """The marketplace's Stripe publishable key, for `Stripe(publishable_key)`."""

    setup_intent_client_secret: NotRequired[str]
    """Set by POST /carts/{url_key}/checkout: confirm it with `stripe.confirmCardSetup()`, then send its `payment_method` to the confirmation."""


class CheckoutPaymentsItem(TypedDict):
    order_id: NotRequired[int]

    client_secret: NotRequired[str]
    """For `stripe.handleNextAction({clientSecret})`."""


class CheckoutAddress(TypedDict):
    """An address saved in the signed-in member's address book, to reuse at checkout."""

    object: NotRequired[str]
    """A saved address of the signed-in member."""

    id: NotRequired[int]
    """Unique identifier of the address."""

    description: NotRequired[str | None]
    """Label the member gives to the address."""

    gender: NotRequired[str | None]

    first_name: NotRequired[str | None]

    last_name: NotRequired[str | None]

    business_name: NotRequired[str | None]

    address_line1: NotRequired[str | None]

    address_line2: NotRequired[str | None]

    address_zipcode: NotRequired[str | None]

    address_city: NotRequired[str | None]

    address_state: NotRequired[str | None]

    address_country: NotRequired[str | None]
    """Country code."""

    mobile: NotRequired[str | None]

    phone: NotRequired[str | None]


class CheckoutBlocker(TypedDict):
    """Something that stops a cart from being paid."""

    code: Literal["cart_empty", "checkout_not_started", "payment_in_progress", "own_listing", "seller_not_ready", "listing_unavailable", "insufficient_quantity", "address_missing", "shipping_country", "mixed_collection", "capture_at_checkout", "payment_unavailable"]
    """`cart_empty`: nothing left to pay in the cart. `checkout_not_started`: call POST /carts/{url_key}/checkout first. `payment_in_progress`: another confirmation of the cart is still running; try again in a moment. `own_listing`: the buyer sells one of the listings. `seller_not_ready`: the seller cannot take orders yet. `listing_unavailable`: the listing is no longer for sale; remove the line. `insufficient_quantity`: the line asks for more than is in stock. `address_missing`: set the checkout address (PUT /carts/{url_key}/checkout-addresses/{id}). `shipping_country`: the delivery method does not ship to the address's country. `mixed_collection`: an order collects from two of a seller's shops. `capture_at_checkout`: the order is charged at once, which only the marketplace's own pages do. `payment_unavailable`: the marketplace does not take this payment outside its own pages."""

    message: str
    """For the buyer."""

    order_id: NotRequired[int]
    """The order it is about."""

    order_item_id: NotRequired[int]
    """The line it is about."""

    listing_id: NotRequired[int]
    """The listing of that line."""


class ErrorResponse(TypedDict):
    """The one error body of the Front API, whatever the route and the status."""

    code: int
    """HTTP status code, repeated in the body."""

    status: Literal["error"]

    message: str
    """Human-readable reason, for a person. Its wording may change: a program reads `error`."""

    error: Literal["bad_request", "invalid_token", "forbidden", "signed_in", "storefront_closed", "external_access_disabled", "invalid_storefront_key", "invalid_server_secret", "cross_site_request", "not_found", "feature_unavailable", "listings_cap_reached", "sellers_cap_reached", "checkout_blocked", "payment_failed", "method_not_allowed", "payload_too_large", "validation_failed", "invalid_credentials", "rate_limited", "server_error", "not_implemented", "service_unavailable"]
    """Stable code of the error, for a program."""

    errors: NotRequired[list[FieldError]]
    """On a `422`: each field refused."""

    order_types: NotRequired[list[ErrorResponseOrderTypesItem]]
    """When the order type is refused: the order types the listing may take."""

    id: NotRequired[int | None]
    """On a listing refused at its update, the listing's id; `null` at its creation."""


class ErrorResponseOrderTypesItem(TypedDict):
    id: NotRequired[int]

    title: NotRequired[str]


class FieldError(TypedDict):
    """One field a `422` refused."""

    field: str
    """The field, dotted when nested."""

    code: str
    """Why, stable: a validation rule (`_required`, `_empty`, `minimum_price`…) or `unknown_option`, `option_not_added`, `not_allowed`."""

    message: str

    value: NotRequired[str | None]
    """For an attribute value refused: the value sent."""

    closest: NotRequired[str | None]
    """For an attribute value refused: the nearest option, if one is near."""


class ListingAsset(TypedDict):
    """A digital file delivered to buyers of a listing."""

    id: NotRequired[int]

    listing_id: NotRequired[int]

    variant_id: NotRequired[int | None]
    """Variant the file belongs to, or `null` for the whole listing."""

    filename: NotRequired[str | None]

    download_url: NotRequired[str | None]
    """Download link of the file."""

    file_size: NotRequired[int | None]
    """Size in bytes."""

    file_type: NotRequired[str | None]
    """Media type of the file."""


class ListingAttachment(TypedDict):
    """A document attached to a listing, such as a user manual or a warranty."""

    id: NotRequired[int]

    app_id: NotRequired[int]
    """Identifier of your marketplace. Returned by the list and get operations only."""

    listing_id: NotRequired[int]
    """Listing the document belongs to."""

    createdBy: NotRequired[int | None]
    """Member who added the document."""

    updatedBy: NotRequired[int | None]
    """Member who last changed the document. Returned by the list and get operations only."""

    name: NotRequired[str | None]
    """Display name of the document."""

    type: NotRequired[Literal["USER_MANUAL", "WARRANTY", "CERTIFICATES", "OTHER", "MEASURE_INSTRUCTIONS"]]

    url: NotRequired[str]
    """Public URL of the stored file."""

    filename: NotRequired[str | None]
    """File name of the stored file."""

    created: NotRequired[str]

    modified: NotRequired[str]


class ListingAttribute(TypedDict):
    """A custom field the marketplace defines for its listings."""

    id: NotRequired[int]

    alias: NotRequired[str]
    """Key of the attribute in a listing's `attributes`."""

    title: NotRequired[str]
    """Label of the attribute. May contain HTML set by the marketplace."""

    sanitized_title: NotRequired[str | None]
    """Label of the attribute with HTML removed (icon tags `<i>` are kept)."""

    input_type: NotRequired[str]
    """Kind of input, for example `select` or `checkbox` for attributes with a list of options."""

    required: NotRequired[bool]
    """Whether a value is required."""

    searchable: NotRequired[bool]
    """Whether the value is used by the marketplace search."""

    search_filter: NotRequired[bool]
    """Whether the attribute is offered as a search filter."""

    sort_priority: NotRequired[int | None]
    """Display order; the list is sorted on it."""


class ListingVariant(TypedDict):
    """A variant of a listing (for example one size or one colour)."""

    object: NotRequired[str]

    id: NotRequired[int]

    external_id: NotRequired[str | None]
    """Your own reference for the variant."""

    listing_id: NotRequired[int]

    price: NotRequired[str | None]

    price_unit: NotRequired[dict[str, object] | None]
    """Price unit of the variant, or `null`."""

    quantity: NotRequired[str | None]
    """Stock of the variant, with four decimal places."""

    sort_priority: NotRequired[int | None]

    sku: NotRequired[str | None]

    title: NotRequired[str | None]

    weight: NotRequired[str | None]

    cover_id: NotRequired[int | None]
    """Identifier of the listing image shown for this variant."""

    barcode: NotRequired[str | None]
    """Barcode of the variant (EAN, UPC…)."""

    inventory_policy: NotRequired[Literal["deny", "continue"]]
    """Whether the variant can still be bought once out of stock: `deny` (no, the default) or `continue` (yes)."""

    options: NotRequired[list[str]]
    """The variant's value of each of the listing's options, in option order."""

    option_value_ids: NotRequired[list[int]]
    """Identifiers of the option values the variant is made of."""

    available: NotRequired[bool]
    """Whether the variant can be bought now: it has stock left or no stock count, it may be sold out of stock (`inventory_policy` `continue`), or its listing does not count stock."""


class Order(TypedDict):
    """An order placed by a customer with one vendor. A checkout with items from several vendors creates one order per vendor."""

    object: NotRequired[str]

    id: NotRequired[int]
    """Unique identifier of the order."""

    number: NotRequired[str]
    """Order number shown to the customer and the vendor. Same value as `order_number`."""

    order_number: NotRequired[str]
    """Order number shown to the customer and the vendor."""

    amount: NotRequired[str]
    """Total amount of the order."""

    amount_with_currency: NotRequired[str]
    """Total amount, formatted with its currency for display."""

    currency: NotRequired[str]
    """Currency code of the order."""

    net_supplier_amount: NotRequired[float | None]
    """Amount due to the vendor for this order. Only returned to the vendor of the order."""

    original_checkout_amount: NotRequired[str | None]
    """Amount of the order at checkout, before any later change (for instance a declined item)."""

    status: NotRequired[Literal["draft", "pending", "new", "accepted", "service_provided", "shipped", "customer_confirmed", "supplier_confirmed", "declined", "completed", "failed", "canceled", "error"]]
    """Status of the order."""

    fulfillment_status: NotRequired[Literal["started", "scheduled", "prepared", "shipped", "in_transit", "available", "delivered", "executed", "canceled", "error"] | None]
    """Progress of the delivery or of the service."""

    refusal_reason: NotRequired[str | None]
    """Reason given by the vendor when declining the order."""

    has_declined_items: NotRequired[bool]
    """Whether the vendor declined some of the items of the order."""

    psp_capture_funds_at_checkout: NotRequired[bool]
    """`true` when the payment was collected at checkout, `false` when it was only authorized at checkout and is collected when the vendor accepts the order."""

    checkout_at: NotRequired[int | None]
    """Checkout date, as a Unix timestamp in seconds. `null` when the checkout did not complete."""

    acceptance_deadline: NotRequired[int]
    """When the order is cancelled unless the vendor accepts it, as a Unix timestamp. Only present while the order is `new` and has an acceptance deadline."""

    checkout_message: NotRequired[str | None]
    """Message left by the customer at checkout."""

    customer: NotRequired[User | int | None]
    """Public profile of the customer, or only the customer's identifier when the profile cannot be loaded. `null` in a guest's cart."""

    supplier: NotRequired[PublicUser | User | int | None]
    """The vendor. In a cart, the vendor's public profile (`null` when the vendor is hidden from visitors). Elsewhere, the vendor's profile, or only the vendor's identifier when the profile cannot be loaded."""

    customer_url: NotRequired[str | None]
    """Link to the order page of the customer on the marketplace."""

    supplier_url: NotRequired[str | None]
    """Link to the sale page of the vendor on the marketplace."""

    hand_delivery_code: NotRequired[str | None]
    """Code that confirms a hand delivery. Only the customer reads it: the customer hands it over at delivery and the vendor types it in. `null` for the vendor."""

    metafields: NotRequired[dict[str, dict[str, object]] | None]
    """Custom data attached to the order, grouped by namespace then keyed by title: `{"namespace": {"title": "value"}}`. `null` when the order has none."""

    cancellation: NotRequired[OrderCancellation | None]
    """Cancellation policy of a booking, in the customer's words, and what cancelling now gives back. `null` when the order type of the order has no cancellation policies."""

    requires_shipping: NotRequired[bool]
    """Whether the order is shipped."""

    shipping_fees_destination: NotRequired[Literal["", "supplier", "platform"]]
    """Who receives the shipping fees: the vendor or the marketplace. Empty when the order is not shipped."""

    shippings: NotRequired[OrderShippings]
    """Shipping details. An empty array (`[]`) when the order is not shipped."""

    billing_address: NotRequired[OrderAddress]

    payout: NotRequired[OrderPayout]
    """Payment of the order to the vendor. Only returned to the vendor of the order."""

    smart_fees: NotRequired[list[OrderSmartFeesItem]]
    """Marketplace fees the signed-in member pays on this order: the customer gets the buyer fees, the vendor the seller fees. Present only when there are some."""

    order_items: NotRequired[list[OrderItem]]
    """Items of the order. Present only when the order has items."""

    store: NotRequired[dict[str, object]]
    """The shop the order is collected from, when the marketplace has several shops per vendor and all items of the order come from the same shop. Absent otherwise."""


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
    """Vendor of the order only: how a canceled booking was split."""

    owner_charge: NotRequired[float]
    """Vendor of the order only: handling fee held back on the vendor's next payout when the vendor canceled."""

    owner_charge_text: NotRequired[str]
    """Vendor of the order only: `owner_charge` formatted with its currency."""


class OrderShippings(TypedDict):
    id: NotRequired[int | None]
    """Identifier of the shipping method."""

    title: NotRequired[str | None]
    """Name of the shipping method."""

    carrier: NotRequired[str | None]
    """Carrier of the shipping method."""

    amount: NotRequired[str | None]
    """Shipping amount."""

    tracking_number: NotRequired[str | None]

    tracking_url: NotRequired[str | None]
    """When a tracking link is known, an HTML link (`<a target="_blank" href="…">tracking number</a>`); otherwise the tracking number itself; `null` without a tracking number."""

    pickup_details: NotRequired[str | None]
    """Address of the pickup point, as HTML with `<br>` line breaks, for relay-point deliveries."""

    pickup_id: NotRequired[str | None]
    """Identifier of the pickup point, for relay-point deliveries."""

    address: NotRequired[OrderAddress]


class OrderPayout(TypedDict):
    status: NotRequired[Literal["not_available", "success"]]
    """`success` once an amount has been paid out to the vendor."""

    amount: NotRequired[str | None]

    amount_with_currency: NotRequired[str | None]

    requested_at: NotRequired[int | None]
    """Unix timestamp in seconds."""

    completed_at: NotRequired[int | None]
    """Unix timestamp in seconds."""

    arrival_date: NotRequired[int | None]
    """Unix timestamp in seconds."""


class OrderSmartFeesItem(TypedDict):
    fee_target: NotRequired[Literal["buyer", "seller"]]
    """Who pays the fee."""

    rule_title: NotRequired[str]
    """Name of the fee rule."""

    fee_amount: NotRequired[str]
    """Fee amount, formatted with two decimals."""


class OrderAddress(TypedDict):
    """A postal address of an order. An empty array (`[]`) when the order has no such address."""

    object: NotRequired[str]

    id: NotRequired[int]

    name: NotRequired[str]
    """Last name followed by first name."""

    street: NotRequired[str]

    street_option: NotRequired[str | None]

    postcode: NotRequired[str]

    city: NotRequired[str]

    state: NotRequired[str | None]

    country: NotRequired[str]

    phone: NotRequired[str | None]

    mobile: NotRequired[str | None]


class OrderAttachment(TypedDict):
    """A file attached to an order by its customer or its vendor."""

    id: NotRequired[int]

    order_id: NotRequired[int]

    createdBy: NotRequired[int]
    """Identifier of the member who attached the file."""

    updatedBy: NotRequired[int | None]
    """Identifier of the member who last changed the attachment. Returned by the list and read operations only."""

    name: NotRequired[str | None]
    """Name given to the attachment."""

    type: NotRequired[Literal["USER_MANUAL", "WARRANTY", "CERTIFICATES", "DELIVERY_BILL", "CUSTOMER_INVOICE", "OTHER"] | None]

    url: NotRequired[str]
    """Public link to the file."""

    filename: NotRequired[str]
    """Name of the stored file."""

    created: NotRequired[str]

    modified: NotRequired[str]


class OrderItem(TypedDict):
    """One line of an order: a listing, its quantity and its options."""

    object: NotRequired[str]

    id: NotRequired[int]

    listing_id: NotRequired[int | None]

    listing_title: NotRequired[str | None]

    listing_sku: NotRequired[str | None]

    listing_image: NotRequired[object | None]
    """Cover image of the listing."""

    listing_unit_price: NotRequired[str | None]
    """Unit price of the listing at checkout."""

    custom_unit_price: NotRequired[str | None]
    """Unit price set for this order, when it differs from the listing price."""

    listing_weight: NotRequired[str | None]
    """Weight of the listing, with four decimals."""

    listing: NotRequired[Listing | None]
    """The listing, without its vendor. `null` when the listing is no longer available."""

    qty: NotRequired[float]
    """Quantity ordered. A decimal number for listings sold in decimal quantities, an integer otherwise."""

    amount: NotRequired[str | None]
    """Total amount of the line, after discount."""

    base_amount: NotRequired[str | None]
    """Total amount of the line before the coupon discount: the same as `amount` without a coupon."""

    coupon_type: NotRequired[str | None]
    """Type of the coupon applied to the line, if any (percentage or fixed amount)."""

    currency: NotRequired[str]

    status: NotRequired[str]
    """Status of the line. `new` until the vendor reviews it."""

    refusal_reason: NotRequired[str | None]
    """Reason given by the vendor when declining this line."""

    token: NotRequired[str | None]
    """Unique key of the line."""

    properties: NotRequired[object | None]
    """Custom properties of the line, as free-form JSON."""

    options: NotRequired[list[OrderItemOptionsItem] | None]
    """Options chosen by the customer. `null` when there are none."""

    variants: NotRequired[list[OrderItemVariantsItem] | None]
    """Variants ordered. `null` when there are none."""

    add_ons: NotRequired[list[OrderItemAddOn] | None]
    """Add-ons chosen by the customer. `null` when there are none."""

    admin_add_ons: NotRequired[list[OrderItemAddOn] | None]
    """Add-ons set by the marketplace. `null` when there are none."""

    downloadable_assets: NotRequired[list[OrderItemDownloadableAssetsItem] | None]
    """Files delivered with the line, for digital products. In a cart, `null` until the vendor accepts the order, and for a line they declined. `null` when there are none."""

    start_datetime: NotRequired[str]
    """Start of the booking. Present only for bookings."""

    start_datetime_format: NotRequired[str]
    """Display format of `start_datetime`. Present only when set."""

    end_datetime: NotRequired[str]
    """End of the booking. Present only for bookings."""

    end_datetime_format: NotRequired[str]
    """Display format of `end_datetime`. Present only when set."""


class OrderItemOptionsItem(TypedDict):
    name: NotRequired[str]

    value: NotRequired[str]


class OrderItemVariantsItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    title: NotRequired[str]

    qty: NotRequired[str]

    unit_weight: NotRequired[str | None]

    total_weight: NotRequired[str | None]

    unit_price: NotRequired[str]

    price_unit_label: NotRequired[str | None]

    amount: NotRequired[str]

    currency: NotRequired[str]


class OrderItemDownloadableAssetsItem(TypedDict):
    object: NotRequired[str]

    title: NotRequired[str]
    """File name."""

    version: NotRequired[str | None]

    download_url: NotRequired[str]

    file_size: NotRequired[int | None]

    file_type: NotRequired[str | None]


class OrderItemAddOn(TypedDict):
    """An add-on of an order line."""

    object: NotRequired[Literal["AddOn", "AdminAddOn"]]

    title: NotRequired[str]

    qty: NotRequired[str]

    unit_price: NotRequired[str]

    amount: NotRequired[float]
    """`qty` times `unit_price`."""

    currency: NotRequired[str]


class OrderMessage(TypedDict):
    """A message of the conversation between the customer and the vendor of an order."""

    object: NotRequired[str]
    """Returned when the message is created only."""

    id: NotRequired[int]

    order_id: NotRequired[int]

    user_id: NotRequired[int]
    """Identifier of the member who wrote the message."""

    role: NotRequired[int]
    """Role of the author: `1` customer, `2` vendor, `3` marketplace."""

    subject: NotRequired[str | None]

    content: NotRequired[str | None]

    created: NotRequired[str]


class OrderTransaction(TypedDict):
    """A payment record attached to an order (payment, refund, payout…). The vendor reads all of them; the customer reads only their own payment (authorisation, capture, refund…), without the commission taken on it. The exchange with the payment provider is not returned."""

    id: NotRequired[int]

    ref_id: NotRequired[int]
    """Identifier of the order."""

    customer_id: NotRequired[int | None]
    """Identifier of the member the record belongs to."""

    psp: NotRequired[str | None]
    """Payment provider."""

    psp_config_id: NotRequired[int | None]
    """Identifier of the payment provider configuration of the marketplace."""

    psp_id: NotRequired[int | None]
    """Identifier of the payment provider, whose name is `psp`."""

    psp_transaction_id: NotRequired[str | None]
    """Identifier of the transaction at the payment provider."""

    type: NotRequired[str | None]
    """Kind of record."""

    total: NotRequired[float | None]

    currency: NotRequired[str | None]

    fees: NotRequired[float | None]
    """Commission taken on the payment. Returned to the vendor only."""

    status: NotRequired[str | None]

    details: NotRequired[str | None]
    """Free-text details."""

    created: NotRequired[str]


class PublicUser(TypedDict):
    """Public profile of a member: what their profile page on the marketplace shows. Returned for the parties of a review, for the vendor of a cart's order, and in the wishlist."""

    object: NotRequired[str]
    """Another member, as anyone may see them."""

    id: NotRequired[int]
    """Unique identifier of the member."""

    key: NotRequired[str | None]
    """Key of the member's public profile: what `GET /directories/{user_key}` and `GET /reviews/user/{user_key}` take, and the segment after `/s/` in `profile_url`. Not guessable, unlike `id`. `null` when the member has no public profile page."""

    public_name: NotRequired[str]
    """Name shown to other members, built from the member's details according to the marketplace's display settings. Plain text, not HTML: escape it where a page prints it."""

    avatar: NotRequired[str | None]
    """URL of the member's profile picture."""

    profile_url: NotRequired[str | None]
    """Public profile page of the member on the marketplace."""

    group: NotRequired[PublicUserGroup]
    """The member group (type of account) the member belongs to."""


class PublicUserGroup(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int | None]

    name: NotRequired[str | None]
    """Name of the group."""

    alias: NotRequired[str | None]
    """Handle of the group."""


class PublicationFee(TypedDict):
    """What the listing owes before it can go online, on a marketplace that sells publications. Until it is paid, the listing stays a draft (or waits for its moderator). The seller pays on the marketplace's page, signed in there."""

    amount: str
    """The amount owed, in `currency`."""

    currency: str

    payment_url: str
    """The marketplace's payment page for this listing."""


class RelatedListing(TypedDict):
    """A relationship from a parent listing to a related listing (for example a cross-sell suggestion)."""

    id: NotRequired[int]

    parent_listing_id: NotRequired[int]
    """Listing the relationship starts from."""

    listing_id: NotRequired[int]
    """Related listing."""

    createdBy: NotRequired[int | None]
    """Member who created the relationship. Always `null` for relationships created through the Front API."""

    type: NotRequired[str]
    """Kind of relationship. `up-sell`, `cross-sell` and `other` are the values the list and delete operations recognise."""

    sort_priority: NotRequired[int]
    """Position of the related listing; lists are sorted on it, lowest first."""

    description: NotRequired[str | None]

    extra: NotRequired[str | None]
    """Free-form extra data."""

    created: NotRequired[str]

    modified: NotRequired[str]


class Review(TypedDict):
    """A review written after an order, by the customer about the vendor or by the vendor about the customer."""

    id: NotRequired[int]
    """Unique identifier of the review."""

    role: NotRequired[int]
    """Who wrote the review: `1` the customer, `2` the vendor."""

    listing_id: NotRequired[int | None]
    """Listing the review is about."""

    user_id: NotRequired[int | None]
    """Identifier of the member who wrote the review."""

    customer_id: NotRequired[int | None]

    supplier_id: NotRequired[int | None]
    """Identifier of the vendor."""

    status: NotRequired[int]
    """`0` waiting to be written, `3` completed, `9` expired."""

    is_public: NotRequired[bool]

    double_blind: NotRequired[bool]
    """Whether the review stays hidden until the other party has reviewed too."""

    note: NotRequired[str]
    """Rating, as a decimal number in a string."""

    review: NotRequired[str | None]
    """Text of the review."""

    answer: NotRequired[str | None]
    """Public answer of the reviewed member."""

    answer_at: NotRequired[str | None]

    completed_at: NotRequired[str | None]

    reviewed_at: NotRequired[str | None]

    created: NotRequired[str]

    modified: NotRequired[str]

    customer: NotRequired[PublicUser | None]
    """Public profile of the customer; `null` when the member is hidden from visitors."""

    supplier: NotRequired[PublicUser | None]
    """Public profile of the vendor; `null` when the member is hidden from visitors."""


class User(TypedDict):
    """A member of the marketplace (a buyer, a vendor, or both). Returned for the signed-in member by `GET /auth/me` and `POST /account/create`, and as the customer or the vendor of a review or an order."""

    object: NotRequired[str]
    """A member of the marketplace, as the Front API returns it."""

    id: NotRequired[int]
    """Unique identifier of the member."""

    key: NotRequired[str | None]
    """Key of the member's public profile: what `GET /directories/{user_key}` and `GET /reviews/user/{user_key}` take, and the segment after `/s/` in `profile_url`. Not guessable, unlike `id`. `null` when the member has no public profile page."""

    external_id: NotRequired[str | None]
    """Identifier of the member in your own system, if you set one."""

    account_type: NotRequired[Literal["individual", "company", "soletrader", "non_profit"] | None]
    """Legal form of the member."""

    first_name: NotRequired[str | None]

    last_name: NotRequired[str | None]

    username: NotRequired[str | None]

    public_name: NotRequired[str]
    """Name shown to other members, built from the member's details according to the marketplace's display settings. Plain text, not HTML: escape it where a page prints it."""

    business_name: NotRequired[str | None]

    email: NotRequired[str]

    avatar: NotRequired[str | None]
    """URL of the member's profile picture."""

    birthday: NotRequired[str | None]

    nationality: NotRequired[str | None]
    """Country code."""

    lang: NotRequired[str | None]
    """Preferred language of the member."""

    locale: NotRequired[str | None]
    """Same value as `lang`."""

    timezone: NotRequired[str | None]

    phone_country_code: NotRequired[str | None]

    phone_number: NotRequired[str | None]

    address_line1: NotRequired[str | None]

    address_line2: NotRequired[str | None]

    address_city: NotRequired[str | None]

    address_zipcode: NotRequired[str | None]

    address_state: NotRequired[str | None]

    address_country: NotRequired[str | None]
    """Country code."""

    company: NotRequired[UserCompany]
    """Company details. Absent when `account_type` is `individual`."""

    group: NotRequired[UserGroup]
    """The member group (type of account) the member belongs to."""

    can_post_listing: NotRequired[bool | None]
    """Whether the member's group may publish listings: `false` without a group, `null` when the group does not say."""

    is_onboarding: NotRequired[bool | None]
    """Whether the member's group is an onboarding group."""

    status: NotRequired[Literal["enabled", "disabled", "unknown"]]
    """Whether the account is active."""

    identity_status: NotRequired[Literal["not_completed", "completed"] | None]
    """Progress of the member's identity verification. Read-only: the member cannot change it."""

    attributes: NotRequired[dict[str, object] | None]
    """Values of the custom member fields defined by the marketplace, keyed by field alias. A value is a string, or a list for multiple-choice fields."""

    metafields: NotRequired[dict[str, dict[str, object]] | None]
    """Custom data attached to the member, grouped by namespace then keyed by title: `{"namespace": {"title": "value"}}`. `null` when the member has none."""

    listing_count: NotRequired[int | None]
    """Number of the member's listings online."""

    listing_count_any_status: NotRequired[int]
    """Number of the member's listings, whatever their status."""

    average_rating: NotRequired[float | None]
    """Average rating received in reviews."""

    review_count: NotRequired[int | None]
    """Number of reviews received."""

    profile_url: NotRequired[str]
    """Public profile page of the member on the marketplace."""

    created_at: NotRequired[str | None]
    """Registration date, as `YYYY-MM-DD HH:MM:SS`."""


class UserCompany(TypedDict):
    object: NotRequired[str]

    name: NotRequired[str | None]
    """Same value as the member's `business_name`."""

    number: NotRequired[str | None]
    """Company registration number."""

    website_url: NotRequired[str | None]

    address_line1: NotRequired[str | None]

    address_line2: NotRequired[str | None]

    address_city: NotRequired[str | None]

    address_zipcode: NotRequired[str | None]

    address_state: NotRequired[str | None]

    address_country: NotRequired[str | None]


class UserGroup(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int | None]

    name: NotRequired[str | None]
    """Name of the group."""

    alias: NotRequired[str | None]
    """Handle of the group."""


class WishlistItem(TypedDict):
    """An entry of the signed-in member's wishlist. A listing entry carries `listing_id` and `listing`; a vendor entry carries `vendor_id` and `user`."""

    listing_id: NotRequired[int]
    """Listing saved in the wishlist (listing entries only)."""

    listing: NotRequired[WishlistItemListing]
    """The saved listing (listing entries only). Only listings that are online appear in the wishlist. Besides the fields below, the object carries display fields computed for the marketplace's own pages."""

    vendor_id: NotRequired[int]
    """Vendor saved in the wishlist (vendor entries only)."""

    user: NotRequired[PublicUser]
    """Public profile of the saved vendor (vendor entries only). Only active vendors appear in the wishlist, and not those hidden from the member."""


class WishlistItemListingImageCover(TypedDict):
    id: NotRequired[int]

    listing_id: NotRequired[int]

    path: NotRequired[str]

    src: NotRequired[str]
    """Same value as `path`."""


class WishlistItemListingCategory(TypedDict):
    id: NotRequired[int]

    title: NotRequired[str]

    slug: NotRequired[str]

    url: NotRequired[str | None]
    """Path of the category page on the marketplace."""


class WishlistItemListingPriceUnit(TypedDict):
    id: NotRequired[int]

    slug: NotRequired[str]

    title: NotRequired[str]


class WishlistItemListing(TypedDict):
    id: NotRequired[int]

    title: NotRequired[str]

    slug: NotRequired[str | None]

    url_key: NotRequired[str | None]

    url: NotRequired[str | None]
    """Path of the listing page on the marketplace."""

    description: NotRequired[str | None]

    price: NotRequired[str | None]
    """Price, as a decimal number in a string."""

    original_price: NotRequired[str | None]
    """Price before discount, as a decimal number in a string."""

    currency: NotRequired[str | None]

    quantity: NotRequired[float | None]

    status: NotRequired[str]

    admin_status: NotRequired[str]

    location: NotRequired[str | None]

    city: NotRequired[str | None]

    state: NotRequired[str | None]

    country: NotRequired[str | None]

    category_id: NotRequired[int | None]

    user_id: NotRequired[int]
    """Identifier of the vendor of the listing. Left out for a listing published anonymously."""

    expiration_date: NotRequired[str | None]

    valid_until: NotRequired[str | None]

    image_cover: NotRequired[WishlistItemListingImageCover | None]
    """First image of the listing."""

    category: NotRequired[WishlistItemListingCategory | None]

    price_unit: NotRequired[WishlistItemListingPriceUnit | None]
    """Unit the price applies to, such as a night or a day."""

    user: NotRequired[PublicUser | None]
    """Public profile of the vendor of the listing. For a listing published anonymously, a stand-in with `public_name` only, and `user_id` is left out. `null` when the vendor is hidden from the member."""
