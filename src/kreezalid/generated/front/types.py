# Generated from front-api.yaml. Do not edit.

from __future__ import annotations

from typing import Literal, TypedDict

from .._compat import NotRequired
from .models import CatalogFacets, CatalogListing, Listing, Pagination, PublicationFee, User

__all__ = [
    "AccountActivateBody",
    "AccountChangePasswordBody",
    "AccountCreateBody",
    "AccountEmailExistsBody",
    "AccountRequestPasswordResetBody",
    "AccountResetPasswordBody",
    "AccountUpdateBody",
    "AuthLoginBody",
    "AuthMeResult",
    "AuthRefreshBody",
    "CartsAddItemBody",
    "CartsListItem",
    "CartsSetShippingMethodBody",
    "CartsUpdateItemBody",
    "CatalogSearchResult",
    "CatalogSearchResultSortOptionsItem",
    "CheckoutConfirmBody",
    "CheckoutStartBody",
    "CheckoutAddressesCreateBody",
    "CheckoutAddressesUpdateBody",
    "DirectoriesGetResult",
    "DirectoriesGetResultGroup",
    "DirectoriesGetResultStore",
    "ListingsCreateBody",
    "ListingsCreateResult",
    "ListingsUpdateBody",
    "ListingsUpdateResult",
    "OrdersAddAttachmentBody",
    "OrdersSendMessageBody",
    "OrdersUpdateBody",
    "OrdersUpdateBodyOrderItemsItem",
    "WishlistAddBody",
]


class AccountActivateBody(TypedDict):
    token: str
    """Token from the confirmation link."""


class AccountChangePasswordBody(TypedDict):
    current_password: str
    """The password in force."""

    password: str
    """The new password, from 8 to 64 characters."""


class AccountCreateBody(TypedDict):
    email: str

    password: str
    """From 8 to 64 characters."""

    first_name: NotRequired[str]

    last_name: NotRequired[str]

    display_name: NotRequired[str]

    username: NotRequired[str]

    business_name: NotRequired[str]

    account_type: NotRequired[Literal["individual", "company", "soletrader", "non_profit"]]

    group_id: NotRequired[int]
    """Member group (type of account) to join. The group must be active, and public or moderated: the other groups are assigned by the marketplace only."""

    external_id: NotRequired[str]
    """Identifier of the member in your own system."""

    lang: NotRequired[str]

    currency: NotRequired[str]

    timezone: NotRequired[str]

    birthday: NotRequired[str]

    nationality: NotRequired[str]
    """Country code."""

    description: NotRequired[str]
    """Presentation shown on the member's profile."""

    phone_country_code: NotRequired[str]

    phone_number: NotRequired[str]

    address_line1: NotRequired[str]

    address_line2: NotRequired[str]

    address_city: NotRequired[str]

    address_zipcode: NotRequired[str]

    address_state: NotRequired[str]

    address_country: NotRequired[str]
    """Country code."""

    company_number: NotRequired[str]
    """Company registration number."""

    company_website_url: NotRequired[str]

    company_address_line1: NotRequired[str]

    company_address_line2: NotRequired[str]

    company_postal_code: NotRequired[str]

    company_city: NotRequired[str]

    company_state: NotRequired[str]

    company_country: NotRequired[str]

    ssn_last_4: NotRequired[str]
    """Last four digits of the member's social security number."""

    meta_title: NotRequired[str]
    """Search-engine title of the member's profile page."""

    meta_description: NotRequired[str]
    """Search-engine description of the member's profile page."""

    meta_keywords: NotRequired[str]

    attributes: NotRequired[dict[str, object]]
    """Values of the custom member fields defined by the marketplace, keyed by field alias. The fields the marketplace keeps for its admins are ignored."""


class AccountEmailExistsBody(TypedDict):
    email: str


class AccountRequestPasswordResetBody(TypedDict):
    email: str


class AccountResetPasswordBody(TypedDict):
    email: str

    password: str
    """The new password, from 8 to 64 characters."""

    token: str
    """Token from the reset link."""


class AccountUpdateBody(TypedDict):
    email: NotRequired[str]
    """New sign-in address. Accepted only when the marketplace lets members change it (its profile form locks it by default), and with `current_password`."""

    current_password: NotRequired[str]
    """The password in force: required to change `email`."""

    image: NotRequired[str]
    """Profile picture."""

    first_name: NotRequired[str]

    last_name: NotRequired[str]

    display_name: NotRequired[str]

    username: NotRequired[str]

    business_name: NotRequired[str]

    account_type: NotRequired[Literal["individual", "company", "soletrader", "non_profit"]]

    group_id: NotRequired[int]
    """Member group to move to. The group must be active, and public or moderated: the other groups are assigned by the marketplace only. The moderators of a moderated group are told of the move."""

    external_id: NotRequired[str]
    """Identifier of the member in your own system."""

    lang: NotRequired[str]

    currency: NotRequired[str]

    timezone: NotRequired[str]

    birthday: NotRequired[str]

    nationality: NotRequired[str]
    """Country code."""

    description: NotRequired[str]
    """Presentation shown on the member's profile."""

    phone_country_code: NotRequired[str]

    phone_number: NotRequired[str]

    address_line1: NotRequired[str]

    address_line2: NotRequired[str]

    address_city: NotRequired[str]

    address_zipcode: NotRequired[str]

    address_state: NotRequired[str]

    address_country: NotRequired[str]
    """Country code."""

    company_number: NotRequired[str]
    """Company registration number."""

    company_website_url: NotRequired[str]

    company_address_line1: NotRequired[str]

    company_address_line2: NotRequired[str]

    company_postal_code: NotRequired[str]

    company_city: NotRequired[str]

    company_state: NotRequired[str]

    company_country: NotRequired[str]

    ssn_last_4: NotRequired[str]
    """Last four digits of the member's social security number."""

    meta_title: NotRequired[str]
    """Search-engine title of the member's profile page."""

    meta_description: NotRequired[str]
    """Search-engine description of the member's profile page."""

    meta_keywords: NotRequired[str]

    attributes: NotRequired[dict[str, object]]
    """Values of the custom member fields defined by the marketplace, keyed by field alias. The fields the marketplace keeps for its admins are ignored."""


class AuthLoginBody(TypedDict):
    email: str

    password: str


class AuthMeResult(TypedDict):
    user: NotRequired[User]

    can_create_listing: NotRequired[bool]
    """Whether the member can create a listing now: their group lets them publish, the marketplace has not reached the number of listings its offer includes, and, unless they are a seller already, nor the number of sellers. Check it before showing a listing form: a creation refused for a cap answers `403` (`listings_cap_reached` or `sellers_cap_reached`)."""


class AuthRefreshBody(TypedDict):
    refresh_token: str
    """The refresh token returned by `POST /auth/login` or by the previous refresh."""


class CartsAddItemBody(TypedDict):
    listing_id: int
    """Id of the listing to add."""

    quantity: NotRequired[int]
    """Number of units to add, a whole number of at least 1."""

    options: NotRequired[dict[str, object]]
    """Options the buyer selected on the listing, as key/value pairs. They are stored on the item as sent."""

    properties: NotRequired[dict[str, object]]
    """Free-form properties of the item (for example a personalisation text), as name/value pairs. They are stored on the item as sent."""

    addons: NotRequired[list[int]]
    """Ids of the listing's add-ons to include. Ids that are not add-ons of this listing are ignored. A single id is accepted too."""

    admin_addons: NotRequired[list[int]]
    """Ids of the marketplace-wide add-ons to include. Ids that do not apply to this listing are ignored. A single id is accepted too."""

    variants: NotRequired[list[int]]
    """Ids of the listing's variants to buy. The item's amount is then the sum of the variants' prices times the quantity. A single id is accepted too."""

    ofid: NotRequired[str]
    """Token of an offer made on this listing to the cart's buyer and not yet closed. Its amount replaces the listing's price. Ignored when `variants` are sent."""


class CartsListItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    url_key: NotRequired[str]

    cart_status: NotRequired[str]
    """State of the cart, such as `open`, `checkout_in_progress` or `closed`."""

    customer_id: NotRequired[int]

    tmp_customer_id: NotRequired[int | None]
    """Set when the cart was started as a guest cart."""

    order_count: NotRequired[int]

    order_item_count: NotRequired[int]

    currency: NotRequired[str]

    created: NotRequired[str]

    modified: NotRequired[str]


class CartsSetShippingMethodBody(TypedDict):
    shipping_method_id: int
    """Id of the shipping method, as returned in `id` by GET /carts/{url_key}/orders/{order_id}/available-shipping-methods for options of type `ShippingRate` or `CustomShippingRate`."""


class CartsUpdateItemBody(TypedDict):
    quantity: int
    """New quantity of the item. To take the item out of the cart, use DELETE on the same path."""


class CatalogSearchResult(TypedDict):
    listings: list[CatalogListing]

    pagination: Pagination

    facets: CatalogFacets

    sort_options: list[CatalogSearchResultSortOptionsItem]
    """The marketplace's sort options."""


class CatalogSearchResultSortOptionsItem(TypedDict):
    handle: NotRequired[str]

    title: NotRequired[str]

    selected: NotRequired[bool]


class CheckoutConfirmBody(TypedDict):
    payment_method: NotRequired[str]
    """The card: the `payment_method` of the SetupIntent confirmed by Stripe.js. Leave it out to confirm again after 3-D Secure."""


class CheckoutStartBody(TypedDict):
    accept_terms: NotRequired[bool]
    """The buyer accepts the marketplace's terms of service. Required when `terms.marketplace.required` is true."""

    accept_seller_terms: NotRequired[list[int]]
    """Ids of the sellers whose terms of sale the buyer accepts: every seller of `terms.sellers`."""

    message: NotRequired[str]
    """A message from the buyer to the sellers, kept on each order."""


class CheckoutAddressesCreateBody(TypedDict):
    description: str
    """Label of the address."""

    gender: NotRequired[str]

    first_name: str

    last_name: str

    business_name: NotRequired[str]

    address_line1: str

    address_line2: NotRequired[str]

    address_zipcode: str

    address_city: str

    address_state: NotRequired[str]

    address_country: str
    """Country code."""

    mobile: str

    phone: NotRequired[str]


class CheckoutAddressesUpdateBody(TypedDict):
    description: NotRequired[str]
    """Label of the address."""

    gender: NotRequired[str]

    first_name: NotRequired[str]

    last_name: NotRequired[str]

    business_name: NotRequired[str]

    address_line1: NotRequired[str]

    address_line2: NotRequired[str]

    address_zipcode: NotRequired[str]

    address_city: NotRequired[str]

    address_state: NotRequired[str]

    address_country: NotRequired[str]
    """Country code."""

    mobile: NotRequired[str]

    phone: NotRequired[str]


class DirectoriesGetResult(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    key: NotRequired[str]
    """Key of the member's public profile, as in the request."""

    public_name: NotRequired[str]
    """Name shown to other members. Plain text, not HTML: escape it where a page prints it."""

    avatar: NotRequired[str | None]
    """URL of the member's profile picture."""

    group: NotRequired[DirectoriesGetResultGroup]
    """The member group the member belongs to."""

    store: NotRequired[DirectoriesGetResultStore]
    """Presentation of the member's store. Both fields are `null` when the member has no store."""


class DirectoriesGetResultGroup(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int | None]

    name: NotRequired[str | None]

    alias: NotRequired[str | None]


class DirectoriesGetResultStore(TypedDict):
    description: NotRequired[str | None]

    cover: NotRequired[str | None]
    """Cover image of the store."""


class ListingsCreateBody(TypedDict):
    title: str

    description: NotRequired[str]
    """Description. HTML is converted to plain text."""

    category_id: NotRequired[int]

    order_type_id: NotRequired[int]
    """Order type of the listing."""

    order_type_url_token: NotRequired[str]
    """URL key of the order type, used when `order_type_id` is not sent."""

    price: NotRequired[float]
    """Required when the order type has prices enabled."""

    sku: NotRequired[str]
    """Required when the order type has SKUs enabled."""

    quantity: NotRequired[int]
    """Stock."""

    external_id: NotRequired[str]
    """Your own reference."""

    location: NotRequired[str]

    city: NotRequired[str]

    state: NotRequired[str]

    country: NotRequired[str]

    lat: NotRequired[float]

    lng: NotRequired[float]

    weight: NotRequired[float]

    visibility: NotRequired[Literal["both", "catalog", "search", "none"]]
    """Defaults to `both`."""

    status: NotRequired[Literal["draft", "published", "archived"]]
    """Defaults to `published`."""

    tags: NotRequired[list[str]]
    """Tags of the listing, as tag IDs, tag terms, or the objects as read (their `id` is used). A term matches a tag whatever its case or accents, and so does the former term of a renamed tag; a term that matches no tag creates the tag offline, until the marketplace accepts it. An ID that matches no tag is ignored."""

    attributes: NotRequired[dict[str, object]]
    """Attribute values keyed by attribute alias (see `GET /listings/attributes`). For `select` and `checkbox` attributes, send option IDs or option titles, as an array or as one string separated by `##`. A title matches an option whatever its case, accents or extra spaces. A value that matches no option is added to the attribute's options, or refused, as the marketplace set the attribute: a refused value refuses the whole listing, with HTTP 422 and nothing saved. Unknown aliases, and attributes the member may not set, are dropped."""

    images: NotRequired[list[str]]
    """Public image URLs. Each image is downloaded and stored by the marketplace; the order of the array is the display order. Images that cannot be fetched are skipped."""


class ListingsCreateResult(TypedDict):
    listing: Listing

    publication_fee: PublicationFee | None
    """What the listing owes before it can go online, `null` when nothing is owed. A listing that owes a fee is kept as a draft until it is paid."""


class ListingsUpdateBody(TypedDict):
    title: NotRequired[str]
    """Title of the listing."""

    description: NotRequired[str]
    """Description. HTML is converted to plain text."""

    category_id: NotRequired[int]

    order_type_url_token: NotRequired[str]
    """URL key of the order type to move the listing to. An approved listing moved into an order type whose listings the marketplace reviews goes back to its review (`admin_status` `waiting`)."""

    price: NotRequired[float]

    sku: NotRequired[str]

    quantity: NotRequired[int]

    external_id: NotRequired[str]

    location: NotRequired[str]

    city: NotRequired[str]

    country: NotRequired[str]

    status: NotRequired[Literal["draft", "published", "archived"]]

    visibility: NotRequired[Literal["both", "catalog", "search", "none"]]

    attributes: NotRequired[dict[str, object]]
    """Attribute values keyed by attribute alias (see `GET /listings/attributes`). For `select` and `checkbox` attributes, send option IDs or option titles, as an array or as one string separated by `##`. A title matches an option whatever its case, accents or extra spaces. A value that matches no option is added to the attribute's options, or refused, as the marketplace set the attribute: a refused value refuses the whole listing, with HTTP 422 and nothing saved. Unknown aliases, and attributes the member may not set, are dropped."""

    tags: NotRequired[list[str]]
    """Tags of the listing, as tag IDs, tag terms, or the objects as read (their `id` is used). A term matches a tag whatever its case or accents, and so does the former term of a renamed tag; a term that matches no tag creates the tag offline, until the marketplace accepts it. An ID that matches no tag is ignored. Sending `tags` replaces all the tags of the listing, and an empty array removes them; omit the field to leave them untouched."""

    medias: NotRequired[list[str]]
    """Image URLs. When the array is not empty, it replaces all the images of the listing, in this order. The URLs are stored as sent, not copied."""


class ListingsUpdateResult(TypedDict):
    listing: Listing

    publication_fee: PublicationFee | None
    """What the listing owes before it can go online, `null` when nothing is owed. A listing that owes a fee is kept as a draft until it is paid."""


class OrdersAddAttachmentBody(TypedDict):
    type: Literal["USER_MANUAL", "WARRANTY", "CERTIFICATES", "DELIVERY_BILL", "CUSTOMER_INVOICE", "OTHER"]
    """Kind of document."""

    name: NotRequired[str]
    """Name to show for the attachment."""

    url: NotRequired[str]
    """Public `http` or `https` link to the file. Links to private or reserved addresses are refused. The stored file keeps the last segment of the link as its name."""

    file: NotRequired[str]
    """The file as a data URI: `data:<media type>;base64,<content>`. The stored file name ends with the subtype of the media type (`pdf` for `application/pdf`)."""


class OrdersSendMessageBody(TypedDict):
    subject: NotRequired[str]

    content: NotRequired[str]

    role: NotRequired[int]
    """Ignored, except when the signed-in member is both the customer (1) and the vendor (2) of the order: it then says which of the two writes. Defaults to the vendor."""


class OrdersUpdateBody(TypedDict):
    order: NotRequired[dict[str, object]]
    """Optional wrapper: when present, the fields are read from it instead of the top level."""

    status: NotRequired[Literal["accepted", "shipped", "service_provided", "customer_confirmed", "declined", "canceled"]]
    """New status of the order: `customer_confirmed` for the customer, the others for the vendor."""

    fulfillment_status: NotRequired[Literal["started", "scheduled", "prepared", "shipped", "in_transit", "available", "delivered", "executed", "canceled", "error"] | None]
    """New fulfillment status of the order."""

    order_items: NotRequired[list[OrdersUpdateBodyOrderItemsItem]]
    """Vendor only. Items of the order to update, each identified by its `id`, with `status` (`accepted` or `declined`, to answer a new order item by item), `refusal_reason` or `external_id`. `items` is accepted as an alias. Every item sent is saved; an item that does not belong to the order refuses the whole update with `422`."""


class OrdersUpdateBodyOrderItemsItem(TypedDict):
    id: int


class WishlistAddBody(TypedDict):
    item_id: NotRequired[int]
    """Identifier of the listing or of the vendor to save."""

    listing_id: NotRequired[int]
    """Accepted instead of `item_id`."""

    type: NotRequired[Literal["listing", "vendor"]]
    """Kind of item to save. With any other value, nothing is saved."""
