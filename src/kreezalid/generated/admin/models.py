# Generated from admin-api.yaml. Do not edit.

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
    "CategoryOrderTypesItem",
    "CheckoutRedirect",
    "Collection",
    "CollectionError",
    "CollectionInput",
    "CollectionModel",
    "CollectionModelChange",
    "CollectionModelInput",
    "CollectionModelMember",
    "CollectionModelMemberInput",
    "CollectionModelResult",
    "CollectionModelSummary",
    "ErrorResponse",
    "Event",
    "ExternalAccount",
    "ExternalAccountTosAcceptance",
    "HttpError",
    "Listing",
    "ListingAddress",
    "ListingCategory",
    "ListingLogisticCategory",
    "ListingMediasItem",
    "ListingOrderType",
    "ListingShippingMethodsItem",
    "ListingMediaVideosItem",
    "ListingOptionsItemValuesItem",
    "ListingOptionsItem",
    "ListingInput",
    "ListingInputAddress",
    "ListingInputCategory",
    "ListingInputLogisticCategory",
    "ListingInputMediasItem",
    "ListingInputOrderType",
    "ListingInputShippingMethodsItem",
    "ListingInputMediaVideosItem",
    "ListingInputOptionsItemValuesItem",
    "ListingInputOptionsItem",
    "Metafield",
    "Order",
    "OrderBillingAddress",
    "OrderCancellationBreakdown",
    "OrderCancellation",
    "OrderItem",
    "OrderItemOptionsItem",
    "OrderItemVariantsItem",
    "OrderItemDownloadableAssetsItem",
    "OrderMessage",
    "PaymentGateway",
    "SmartFees",
]


class Category(TypedDict):
    """A listing category. Categories can contain sub-categories, to any depth."""

    id: NotRequired[int]
    """Category's unique identifier"""

    object: NotRequired[str]

    title: NotRequired[str]

    product_count: NotRequired[int | None]
    """Number of listings in the category, sub-categories included"""

    child_count: NotRequired[int | None]
    """Number of direct sub-categories"""

    image: NotRequired[str | None]
    """Image of the category"""

    image_alt: NotRequired[str | None]
    """Alternative text of the image"""

    order_types: NotRequired[list[CategoryOrderTypesItem]]
    """Order types available in this category. Present only when the category has some."""

    parent_id: NotRequired[int | None]
    """Unique identifier of the parent category, null for a top-level category"""

    slug: NotRequired[str | None]

    url: NotRequired[str | None]
    """Path of the category page on your marketplace"""

    children: NotRequired[list[dict[str, object]]]
    """Sub-categories, each with the same fields as a category (except `order_types` and `parent_id`) and its own `children`."""


class CategoryOrderTypesItem(TypedDict):
    id: NotRequired[int]

    title: NotRequired[str]


class CheckoutRedirect(TypedDict):
    """A redirect of the checkout to your own page."""

    id: NotRequired[int]

    object: NotRequired[str]
    """Returned when you retrieve or create one redirect, not in the list"""

    checkout_step: NotRequired[Literal["cart", "shipping"]]
    """Step after which the customer is redirected"""

    redirect_url: NotRequired[str]
    """Your page"""

    status: NotRequired[Literal["active", "inactive"]]

    created: NotRequired[str]


class Collection(TypedDict):
    """Represents a logical group of listings, such as construction projects or promotions, or a storefront page presenting listings or users. A collection made by a collection model follows its model's conditions; its fields left null show the model's patterns."""

    id: NotRequired[int]
    """Collection's unique identifier"""

    handle: str
    """URL-friendly identifier for the collection (slug)"""

    source_handle: NotRequired[str | None]
    """The code an integrator sent as its handle, kept as sent when it was not lowercase letters, digits and dashes (the handle is then derived from it); null otherwise. Calls may name the collection by either"""

    title: NotRequired[str | None]
    """Human-readable title of the collection. An integrator's collection may have none (absent or null); a storefront collection always has one, or null on a collection made by a model for the model's pattern"""

    metadata: NotRequired[dict[str, object] | None]
    """Flexible metadata container for the collection"""

    parent_handle: NotRequired[str | None]
    """Handle of the parent collection, if this is a sub-collection. It is not returned in responses: list a parent's sub-collections with `GET /collections/{parent_handle}`."""

    storefront_enabled: NotRequired[bool]
    """Whether the collection is a storefront page, at /{handle}"""

    is_online: NotRequired[bool]
    """Whether its page is online"""

    type: NotRequired[str]
    """What it presents: `listing` or `user`"""

    page_title: NotRequired[str | None]
    """The title its page shows. On a collection made by a model: null for the model's pattern, empty for nothing, or its own"""

    subtitle: NotRequired[str | None]
    """Same three states as page_title"""

    description: NotRequired[str | None]
    """HTML; same three states as page_title"""

    image: NotRequired[str | None]
    """Path of its image on the CDN, uploaded in the back office. On a collection made by a model: null for the model's image, empty for none"""

    image_alt: NotRequired[str | None]
    """Alternative text of the image (the image itself is uploaded in the back office)"""

    rules: NotRequired[dict[str, object] | None]
    """Its conditions: `inclusion` {`type`: AND or OR, `rules`: [...]} and `exclusion` [...]. Read-only on a collection made by a model"""

    sort_by: NotRequired[str | None]
    """Reserved for the order of the items on its page; not used yet"""

    template: NotRequired[str | None]
    """Suffix of the theme's collection template; empty, the default one"""

    thumbnail: NotRequired[str | None]
    """Snippet drawing each item; empty, the default card of its type"""

    canonical_url: NotRequired[str | None]
    """Full URL; never inherited"""

    meta_title: NotRequired[str | None]
    """SEO title"""

    meta_description: NotRequired[str | None]
    """SEO description"""

    meta_keywords: NotRequired[str | None]
    """SEO keywords"""

    no_index: NotRequired[bool | None]
    """Kept out of search engines; null on a collection made by a model: as the model"""

    no_follow: NotRequired[bool | None]
    """Links not followed; null on a collection made by a model: as the model"""

    sitemap_changefreq: NotRequired[str | None]
    """always, hourly, daily, weekly, monthly, yearly or never"""

    sitemap_priority: NotRequired[str | None]
    """From 0 to 1, with one decimal place"""

    model_id: NotRequired[int | None]
    """The id of the collection model it is made by; read-only"""

    model_handle: NotRequired[str | None]
    """The handle of that model; read-only"""

    pivot_value: NotRequired[str | None]
    """The model's value it stands for; read-only"""

    pivot_label: NotRequired[str | None]
    """The label of that value; read-only"""

    model_pivot: NotRequired[dict[str, object] | None]
    """The criterion its model varies on: `type`, `field` (an attribute's alias) and a readable `name`"""

    created_at: NotRequired[str | None]
    """Collection creation date, `null` for a collection saved before dates were recorded"""

    updated_at: NotRequired[str | None]
    """Date of last update, `null` for a collection saved before dates were recorded"""


class CollectionError(TypedDict):
    """Why a collection or collection model request was refused."""

    success: NotRequired[bool]

    message: NotRequired[str]

    errors: NotRequired[object]
    """The problems found: for a collection, field by field, the rules not met and their messages. Present only when there are some."""


class CollectionInput(TypedDict):
    """Represents a logical group of listings, such as construction projects or promotions, or a storefront page presenting listings or users. A collection made by a collection model follows its model's conditions; its fields left null show the model's patterns."""

    id: NotRequired[int]
    """Collection's unique identifier"""

    handle: str
    """URL-friendly identifier for the collection (slug)"""

    source_handle: NotRequired[str | None]
    """The code an integrator sent as its handle, kept as sent when it was not lowercase letters, digits and dashes (the handle is then derived from it); null otherwise. Calls may name the collection by either"""

    title: NotRequired[str | None]
    """Human-readable title of the collection. An integrator's collection may have none (absent or null); a storefront collection always has one, or null on a collection made by a model for the model's pattern"""

    metadata: NotRequired[dict[str, object] | None]
    """Flexible metadata container for the collection"""

    parent_handle: NotRequired[str | None]
    """Handle of the parent collection, if this is a sub-collection. It is not returned in responses: list a parent's sub-collections with `GET /collections/{parent_handle}`."""

    storefront_enabled: NotRequired[bool]
    """Whether the collection is a storefront page, at /{handle}"""

    is_online: NotRequired[bool]
    """Whether its page is online"""

    type: NotRequired[str]
    """What it presents: `listing` or `user`"""

    page_title: NotRequired[str | None]
    """The title its page shows. On a collection made by a model: null for the model's pattern, empty for nothing, or its own"""

    subtitle: NotRequired[str | None]
    """Same three states as page_title"""

    description: NotRequired[str | None]
    """HTML; same three states as page_title"""

    image: NotRequired[str | None]
    """Path of its image on the CDN, uploaded in the back office. On a collection made by a model: null for the model's image, empty for none"""

    image_alt: NotRequired[str | None]
    """Alternative text of the image (the image itself is uploaded in the back office)"""

    rules: NotRequired[dict[str, object] | None]
    """Its conditions: `inclusion` {`type`: AND or OR, `rules`: [...]} and `exclusion` [...]. Read-only on a collection made by a model"""

    sort_by: NotRequired[str | None]
    """Reserved for the order of the items on its page; not used yet"""

    template: NotRequired[str | None]
    """Suffix of the theme's collection template; empty, the default one"""

    thumbnail: NotRequired[str | None]
    """Snippet drawing each item; empty, the default card of its type"""

    canonical_url: NotRequired[str | None]
    """Full URL; never inherited"""

    meta_title: NotRequired[str | None]
    """SEO title"""

    meta_description: NotRequired[str | None]
    """SEO description"""

    meta_keywords: NotRequired[str | None]
    """SEO keywords"""

    no_index: NotRequired[bool | None]
    """Kept out of search engines; null on a collection made by a model: as the model"""

    no_follow: NotRequired[bool | None]
    """Links not followed; null on a collection made by a model: as the model"""

    sitemap_changefreq: NotRequired[str | None]
    """always, hourly, daily, weekly, monthly, yearly or never"""

    sitemap_priority: NotRequired[str | float | None]
    """From 0 to 1, with one decimal place"""

    model_id: NotRequired[int | None]
    """The id of the collection model it is made by; read-only"""

    model_handle: NotRequired[str | None]
    """The handle of that model; read-only"""

    pivot_value: NotRequired[str | None]
    """The model's value it stands for; read-only"""

    pivot_label: NotRequired[str | None]
    """The label of that value; read-only"""

    model_pivot: NotRequired[dict[str, object] | None]
    """The criterion its model varies on: `type`, `field` (an attribute's alias) and a readable `name`"""

    created_at: NotRequired[str | None]
    """Collection creation date, `null` for a collection saved before dates were recorded"""

    updated_at: NotRequired[str | None]
    """Date of last update, `null` for a collection saved before dates were recorded"""


class CollectionModel(TypedDict):
    """A collection model makes one storefront collection per value of a criterion and keeps them in step. Its text fields are patterns: `{value}` stands for each value's label. A collection leaving a field unset (null) shows the pattern; one setting it keeps its own."""

    id: NotRequired[int]

    handle: str
    """Internal handle, unique among models: a model has no page, so it holds no address of the site. Set at creation and never changed after: themes read a model by it"""

    title: str
    """The model's own name"""

    type: NotRequired[Literal["listing", "user"]]
    """What its collections present"""

    rules: NotRequired[dict[str, object] | None]
    """The conditions every collection shares, all of them met: `inclusion` {`type`: AND, `rules`: [...]} and `exclusion` [...]"""

    pivot: dict[str, object]
    """The criterion that varies: `type` (attribute, category, seller_group, order_type, city, country, department or tag; for users: seller_group, city, country, department), `field` (an attribute's alias) and `values`, in order, each a `value` and its `label`. Sent, it replaces the previous criterion whole."""

    criterion: NotRequired[dict[str, object]]
    """The criterion as a person reads it"""

    sort_by: NotRequired[Literal["alphabetical", "count", "manual"]]
    """The order of its collections: by label, by how many items each presents (the fullest first), or the order of the values"""

    hide_empty: NotRequired[bool]
    """Whether the theme's link block (Liquid `collection_models.<handle>.collections`) leaves out the collections presenting no item, counted every quarter of an hour; their pages stay online"""

    handle_pattern: str
    """Its collections' handle, with {value}"""

    title_pattern: NotRequired[str | None]
    """Its collections' name, with {value}; empty, the value's label"""

    page_title: NotRequired[str | None]

    subtitle: NotRequired[str | None]

    description: NotRequired[str | None]
    """HTML"""

    image: NotRequired[str | None]
    """Path of its collections' image on the CDN, uploaded in the back office"""

    image_alt: NotRequired[str | None]
    """The image itself is uploaded in the back office"""

    template: NotRequired[str | None]
    """Suffix of the theme's collection template"""

    thumbnail: NotRequired[str | None]
    """Snippet drawing each item"""

    meta_title: NotRequired[str | None]

    meta_description: NotRequired[str | None]

    meta_keywords: NotRequired[str | None]

    no_index: NotRequired[bool]
    """Its collections' default"""

    no_follow: NotRequired[bool]
    """Its collections' default"""

    sitemap_changefreq: NotRequired[str | None]
    """always, hourly, daily, weekly, monthly, yearly or never"""

    sitemap_priority: NotRequired[str | None]
    """From 0 to 1, with one decimal place"""

    created_at: NotRequired[str]
    """Model creation date; absent from a preview (dry_run) of a new model"""

    updated_at: NotRequired[str]
    """Date of last update; absent from a preview (dry_run) of a new model"""

    collections: NotRequired[list[CollectionModelMember | CollectionModelSummary]]
    """Its collections, in its order: in short in a list of models; as they show (each unset field filled from the pattern, with `replaced` and `count`) for one model"""


class CollectionModelChange(TypedDict):
    """What saving a model does to one of its collections"""

    action: NotRequired[Literal["create", "update", "online", "offline"]]
    """create: a new value's collection; update: its conditions rewritten; online: a value put back; offline: a value taken out (its texts kept)"""

    value: NotRequired[str]

    label: NotRequired[str]

    handle: NotRequired[str]
    """The collection's handle"""

    collection_id: NotRequired[int | None]
    """The collection's id; null for one still to create"""

    reason: NotRequired[Literal["page", "route", "collection"] | None]
    """For a create whose address was held: what held it. The collection then takes the first free -2, -3…"""

    wanted: NotRequired[str | None]
    """For a create: the address the pattern gave"""


class CollectionModelInput(TypedDict):
    """A collection model makes one storefront collection per value of a criterion and keeps them in step. Its text fields are patterns: `{value}` stands for each value's label. A collection leaving a field unset (null) shows the pattern; one setting it keeps its own."""

    id: NotRequired[int]

    handle: str
    """Internal handle, unique among models: a model has no page, so it holds no address of the site. Set at creation and never changed after: themes read a model by it"""

    title: str
    """The model's own name"""

    type: NotRequired[Literal["listing", "user"]]
    """What its collections present"""

    rules: NotRequired[dict[str, object] | None]
    """The conditions every collection shares, all of them met: `inclusion` {`type`: AND, `rules`: [...]} and `exclusion` [...]"""

    pivot: dict[str, object]
    """The criterion that varies: `type` (attribute, category, seller_group, order_type, city, country, department or tag; for users: seller_group, city, country, department), `field` (an attribute's alias) and `values`, in order, each a `value` and its `label`. Sent, it replaces the previous criterion whole."""

    criterion: NotRequired[dict[str, object]]
    """The criterion as a person reads it"""

    sort_by: NotRequired[Literal["alphabetical", "count", "manual"]]
    """The order of its collections: by label, by how many items each presents (the fullest first), or the order of the values"""

    hide_empty: NotRequired[bool]
    """Whether the theme's link block (Liquid `collection_models.<handle>.collections`) leaves out the collections presenting no item, counted every quarter of an hour; their pages stay online"""

    handle_pattern: str
    """Its collections' handle, with {value}"""

    title_pattern: NotRequired[str | None]
    """Its collections' name, with {value}; empty, the value's label"""

    page_title: NotRequired[str | None]

    subtitle: NotRequired[str | None]

    description: NotRequired[str | None]
    """HTML"""

    image: NotRequired[str | None]
    """Path of its collections' image on the CDN, uploaded in the back office"""

    image_alt: NotRequired[str | None]
    """The image itself is uploaded in the back office"""

    template: NotRequired[str | None]
    """Suffix of the theme's collection template"""

    thumbnail: NotRequired[str | None]
    """Snippet drawing each item"""

    meta_title: NotRequired[str | None]

    meta_description: NotRequired[str | None]

    meta_keywords: NotRequired[str | None]

    no_index: NotRequired[bool]
    """Its collections' default"""

    no_follow: NotRequired[bool]
    """Its collections' default"""

    sitemap_changefreq: NotRequired[str | None]
    """always, hourly, daily, weekly, monthly, yearly or never"""

    sitemap_priority: NotRequired[str | float | None]
    """From 0 to 1, with one decimal place"""

    created_at: NotRequired[str]
    """Model creation date; absent from a preview (dry_run) of a new model"""

    updated_at: NotRequired[str]
    """Date of last update; absent from a preview (dry_run) of a new model"""

    collections: NotRequired[list[CollectionModelMemberInput | CollectionModelSummary]]
    """Its collections, in its order: in short in a list of models; as they show (each unset field filled from the pattern, with `replaced` and `count`) for one model"""


class CollectionModelMember(Collection):
    """One of a model's collections as it shows: each field it leaves unset filled from the model's pattern."""

    replaced: NotRequired[list[str]]
    """The fields it sets itself, an empty one included"""

    count: NotRequired[int]
    """How many items it presents"""


class CollectionModelMemberInput(CollectionInput):
    """One of a model's collections as it shows: each field it leaves unset filled from the model's pattern."""

    replaced: NotRequired[list[str]]
    """The fields it sets itself, an empty one included"""

    count: NotRequired[int]
    """How many items it presents"""


class CollectionModelResult(TypedDict):
    """A collection model as saved (or as it would be), and the changes to its collections"""

    dry_run: NotRequired[bool]
    """True when nothing was written"""

    model: NotRequired[CollectionModel]

    plan: NotRequired[list[CollectionModelChange]]
    """One change per collection concerned; a collection already in step is not in it"""


class CollectionModelSummary(TypedDict):
    """One of a model's collections in short, as a list of models gives it."""

    id: NotRequired[int]

    handle: NotRequired[str]

    pivot_value: NotRequired[str]
    """The model's value it stands for"""

    label: NotRequired[str]
    """The label of that value"""

    is_online: NotRequired[bool]


class ErrorResponse(TypedDict):
    """Error body returned when the API refuses a request."""

    code: NotRequired[int]
    """HTTP status code, repeated in the body."""

    status: NotRequired[str]

    message: NotRequired[str]


class Event(TypedDict):
    id: NotRequired[int]
    """Event's unique identifier"""

    type: NotRequired[str]

    status: NotRequired[str]

    object: NotRequired[str]

    object_id: NotRequired[int]

    created: NotRequired[str]


class ExternalAccount(TypedDict):
    """The account of one of your users at a payment gateway."""

    id: NotRequired[int]
    """Identifier of the external account"""

    object: NotRequired[str]
    """Returned when you create or update an account, not in the list"""

    type: NotRequired[str | None]
    """Role of the account: `supplier` for a vendor, `customer` for a customer"""

    gateway_id: NotRequired[int | None]
    """Identifier of the payment gateway"""

    external_account_id: NotRequired[str | None]
    """Identifier of the account at the payment provider"""

    properties: NotRequired[dict[str, object] | None]
    """Your own data about the account"""

    tos_acceptance: NotRequired[ExternalAccountTosAcceptance]
    """When and from where the user accepted the payment provider's terms"""

    created: NotRequired[str]


class ExternalAccountTosAcceptance(TypedDict):
    date: NotRequired[str | None]

    user_agent: NotRequired[str | None]

    ip: NotRequired[str | None]


class HttpError(TypedDict):
    """Error body of a request refused before it reaches the endpoint."""

    message: NotRequired[str]

    url: NotRequired[str]
    """The path requested."""

    code: NotRequired[int]
    """HTTP status code, repeated in the body."""


class Listing(TypedDict):
    """A listing (product or service) of your marketplace. Read-only fields are returned in responses; write-only fields are only accepted when you create or update a listing."""

    id: NotRequired[int]
    """Listing's unique identifier"""

    object: NotRequired[str]

    admin_status: NotRequired[Literal["waiting", "approved", "rejected", "blocked"]]
    """Admin validation status of the listing: waiting (awaiting approval), approved (visible if the status is also published), rejected or blocked (hidden from the marketplace). On creation it defaults to approved, or to blocked when `is_online` is 0."""

    attributes: NotRequired[dict[str, object] | None]
    """Values of the listing attributes, keyed by attribute alias (see List listing attributes). When writing: For a `select` or `checkbox` attribute, send option identifiers or option titles (several values as an array, or as one string separated by `##`). A title matches an option whatever its case, accents or extra spaces. A value that matches no option is added to the options, or refused, as the attribute's `unknown_option` says (see List listing attributes): a refused value refuses the whole listing, with HTTP 422 and nothing saved. Unknown aliases are ignored. An attribute required in the listing's category must have a value when the listing is created or moves to another category; on any other update, only the required attributes sent are checked. A missing value refuses the listing with HTTP 422, code `_required`."""

    add_ons: NotRequired[list[AddOn] | None]
    """Add-ons of the listing, null when there are none"""

    address: NotRequired[ListingAddress]
    """Address of the listing, grouped"""

    category: NotRequired[ListingCategory | None]
    """Category of the listing. On write you can also send `category` with an `id`, or with a `title` matching an existing category, instead of `category_id`."""

    category_id: NotRequired[int]
    """Unique identifier of the listing's category. Required on creation."""

    city: NotRequired[str | None]

    country: NotRequired[str | None]

    cover: NotRequired[str | None]
    """URL of the cover image"""

    currency: NotRequired[str]

    date_online: NotRequired[str | None]
    """Date the listing went online"""

    description: NotRequired[str | None]
    """Description of the listing. Required on creation. HTML you send is converted to plain text."""

    external_id: NotRequired[str | None]
    """Your own reference for the listing"""

    formatted_price: NotRequired[str | None]
    """Price formatted for display, with its currency and price unit; may contain HTML"""

    is_online: NotRequired[bool]
    """Set to 0 on creation to create the listing as a draft, blocked by an admin, unless you send `status` or `admin_status` yourself."""

    lat: NotRequired[str | None]

    lng: NotRequired[str | None]

    location: NotRequired[str | None]

    min_qty: NotRequired[float | None]
    """Minimum quantity a buyer must order"""

    logistic_category: NotRequired[ListingLogisticCategory | None]
    """Logistic category of the listing"""

    medias: NotRequired[list[ListingMediasItem] | None]
    """Images attached to the listing, as returned in responses, null when there are none. On create and update this name is also accepted as an alias of `images` and takes the same value, a list of image URLs; if both are sent, `images` wins. Prefer `images` when writing — the alias exists so that posting back the field name you read does not fail silently."""

    images: NotRequired[list[str]]
    """Images to attach to the listing, as a JSON array of publicly reachable image URLs; a single URL on its own is accepted too. Each URL is downloaded server-side and re-uploaded to our own storage, so the source only needs to stay reachable for the duration of the request; the stored copy is returned in `medias`. The order of the array is the display order. On update, sending images replaces the whole set, so any existing image you want to keep must be sent again. Omit the field to leave the current images untouched. `medias` is accepted as an alias of this field."""

    order_type_id: NotRequired[int]
    """Unique identifier of the listing's order type (see List order types). On creation, when it is missing or unknown, the first available order type is used."""

    order_type_url_token: NotRequired[str]
    """URL token of an order type (see List order types), as an alternative to `order_type_id`"""

    order_type: NotRequired[ListingOrderType]
    """Order type of the listing"""

    original_price: NotRequired[str | None]
    """Price before discount"""

    on_homepage: NotRequired[bool]
    """Whether the listing is shown on the homepage"""

    price: NotRequired[str | None]
    """Price of the listing. Required (and not zero) on creation."""

    price_unit: NotRequired[str | None]
    """Title of the price unit, for example per night"""

    price_with_currency: NotRequired[str]

    quantity: NotRequired[float | None]
    """Quantity available for sale"""

    quantity_selector: NotRequired[str | None]

    requires_shipping: NotRequired[bool]

    sku: NotRequired[str | None]

    shipping_methods: NotRequired[list[ListingShippingMethodsItem] | None]
    """Shipping methods selected for the listing"""

    slug: NotRequired[str | None]

    state: NotRequired[str | None]

    status: NotRequired[Literal["draft", "published", "archived"]]
    """Public status of the listing: draft, published (visible) or archived (hidden). On creation, a listing is created as published, or as a draft when `is_online` is 0 and no status is sent."""

    supplier: NotRequired[User | None]
    """Vendor of the listing. Same value as `owner`, kept for compatibility: read `owner`."""

    owner: NotRequired[User]

    tags: NotRequired[list[ListingTag | int | str]]
    """Tags of the listing (the Listing tags app), in the order of the marketplace's list of tags. Read: one object per tag, offline tags included (`online` is false for them); an empty array when the app is off. Write: tag identifiers, tag terms, or the objects as read (their `id` is used); a single value on its own is accepted too. A term matches a tag whatever its case or accents, and so does the former term of a renamed tag; a term that matches no tag creates the tag, online at once. An identifier that matches no tag is ignored. On update, sending `tags` replaces all the tags of the listing, and an empty array removes them; omit the field to leave them untouched."""

    user: NotRequired[User | None]
    """Vendor of the listing. Same value as `owner`, kept for compatibility: read `owner`."""

    user_id: NotRequired[int]
    """Unique identifier of the vendor (user) who owns the listing. Required on creation."""

    title: NotRequired[str]
    """Title of the listing. Required on creation."""

    url: NotRequired[str]
    """Full URL of the listing page on your marketplace"""

    variants: NotRequired[list[Variant] | None]
    """Variants of the listing, null when there are none. On update, send the full list: each variant is matched to an existing one by `external_id`, then by `sku`; a variant with no match is created, and every existing variant missing from the list is deleted."""

    visibility: NotRequired[Literal["both", "catalog", "search", "none"]]
    """Where the listing is displayed: both (catalog and search), catalog (only the catalog), search (only search results) or none (not visible). Defaults to both on creation."""

    weight: NotRequired[str | None]

    weight_unit: NotRequired[str | None]

    metafields: NotRequired[dict[str, object] | None]
    """Metafields of the listing, grouped by namespace then by title"""

    next_date: NotRequired[str | None]
    """Date of the next availability, for listings that have one"""

    settings: NotRequired[dict[str, object]]
    """Settings the listing inherits from its order type, such as whether payment, shipping or stock are enabled"""

    audience: NotRequired[Literal["public", "pro", "both"]]
    """Who the listing is shown to: the public space, the pro space, or both"""

    cancellation_policy: NotRequired[dict[str, object] | None]
    """The cancellation terms the vendor set, when the listing's order type lets vendors set them; `null` otherwise"""

    has_variants: NotRequired[bool]
    """Whether the listing has variants"""

    media_videos: NotRequired[list[ListingMediaVideosItem] | None]
    """Videos of the listing, `null` when it has none"""

    options: NotRequired[list[ListingOptionsItem] | None]
    """The options the variants are made of (size, colour…), with their values; `null` without variants"""

    owner_hidden: NotRequired[bool]
    """Whether the listing is published anonymously: `owner`, `user` and `supplier` are then a stand-in, without id or link"""

    price_from: NotRequired[float | None]
    """The lowest price over the variants in stock, for a "from" price; the listing's price without variants"""

    properties: NotRequired[dict[str, object] | None]
    """Extra key/value properties of the listing, `null` when it has none"""

    public_price: NotRequired[str | float | None]
    """The public space's price of a listing shown at its trade price in the pro space, when higher; `null` everywhere else"""

    store: NotRequired[dict[str, object]]
    """Shop of the vendor that holds the item. Present only when your marketplace lets vendors manage several shops and the listing is assigned to one."""

    impact: NotRequired[dict[str, object]]
    """Estimated environmental impact of the listing. Present only when your marketplace has the Impact app and the listing has an estimate."""

    valid_until: NotRequired[str]
    """End of validity of the listing, as `YYYY-MM-DD HH:MM:SS`. Present only when set."""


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


class ListingOrderType(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    title: NotRequired[str]

    transaction_type: NotRequired[str]

    enable_cart: NotRequired[bool]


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


class ListingInput(TypedDict):
    """A listing (product or service) of your marketplace. Read-only fields are returned in responses; write-only fields are only accepted when you create or update a listing."""

    id: NotRequired[int]
    """Listing's unique identifier"""

    object: NotRequired[str]

    admin_status: NotRequired[Literal["waiting", "approved", "rejected", "blocked"]]
    """Admin validation status of the listing: waiting (awaiting approval), approved (visible if the status is also published), rejected or blocked (hidden from the marketplace). On creation it defaults to approved, or to blocked when `is_online` is 0."""

    attributes: NotRequired[dict[str, object] | None]
    """Values of the listing attributes, keyed by attribute alias (see List listing attributes). When writing: For a `select` or `checkbox` attribute, send option identifiers or option titles (several values as an array, or as one string separated by `##`). A title matches an option whatever its case, accents or extra spaces. A value that matches no option is added to the options, or refused, as the attribute's `unknown_option` says (see List listing attributes): a refused value refuses the whole listing, with HTTP 422 and nothing saved. Unknown aliases are ignored. An attribute required in the listing's category must have a value when the listing is created or moves to another category; on any other update, only the required attributes sent are checked. A missing value refuses the listing with HTTP 422, code `_required`."""

    add_ons: NotRequired[list[AddOnInput] | None]
    """Add-ons of the listing, null when there are none"""

    address: NotRequired[ListingInputAddress]
    """Address of the listing, grouped"""

    category: NotRequired[ListingInputCategory | None]
    """Category of the listing. On write you can also send `category` with an `id`, or with a `title` matching an existing category, instead of `category_id`."""

    category_id: NotRequired[int]
    """Unique identifier of the listing's category. Required on creation."""

    city: NotRequired[str | None]

    country: NotRequired[str | None]

    cover: NotRequired[str | None]
    """URL of the cover image"""

    currency: NotRequired[str]

    date_online: NotRequired[str | None]
    """Date the listing went online"""

    description: NotRequired[str | None]
    """Description of the listing. Required on creation. HTML you send is converted to plain text."""

    external_id: NotRequired[str | None]
    """Your own reference for the listing"""

    formatted_price: NotRequired[str | None]
    """Price formatted for display, with its currency and price unit; may contain HTML"""

    is_online: NotRequired[bool]
    """Set to 0 on creation to create the listing as a draft, blocked by an admin, unless you send `status` or `admin_status` yourself."""

    lat: NotRequired[str | float | None]

    lng: NotRequired[str | float | None]

    location: NotRequired[str | None]

    min_qty: NotRequired[float | None]
    """Minimum quantity a buyer must order"""

    logistic_category: NotRequired[ListingInputLogisticCategory | None]
    """Logistic category of the listing"""

    medias: NotRequired[list[ListingInputMediasItem] | None]
    """Images attached to the listing, as returned in responses, null when there are none. On create and update this name is also accepted as an alias of `images` and takes the same value, a list of image URLs; if both are sent, `images` wins. Prefer `images` when writing — the alias exists so that posting back the field name you read does not fail silently."""

    images: NotRequired[list[str]]
    """Images to attach to the listing, as a JSON array of publicly reachable image URLs; a single URL on its own is accepted too. Each URL is downloaded server-side and re-uploaded to our own storage, so the source only needs to stay reachable for the duration of the request; the stored copy is returned in `medias`. The order of the array is the display order. On update, sending images replaces the whole set, so any existing image you want to keep must be sent again. Omit the field to leave the current images untouched. `medias` is accepted as an alias of this field."""

    order_type_id: NotRequired[int]
    """Unique identifier of the listing's order type (see List order types). On creation, when it is missing or unknown, the first available order type is used."""

    order_type_url_token: NotRequired[str]
    """URL token of an order type (see List order types), as an alternative to `order_type_id`"""

    order_type: NotRequired[ListingInputOrderType]
    """Order type of the listing"""

    original_price: NotRequired[str | float | None]
    """Price before discount"""

    on_homepage: NotRequired[bool]
    """Whether the listing is shown on the homepage"""

    price: NotRequired[str | float | None]
    """Price of the listing. Required (and not zero) on creation."""

    price_unit: NotRequired[str | None]
    """Title of the price unit, for example per night"""

    price_with_currency: NotRequired[str]

    quantity: NotRequired[float | None]
    """Quantity available for sale"""

    quantity_selector: NotRequired[str | None]

    requires_shipping: NotRequired[bool]

    sku: NotRequired[str | None]

    shipping_methods: NotRequired[list[ListingInputShippingMethodsItem] | None]
    """Shipping methods selected for the listing"""

    slug: NotRequired[str | None]

    state: NotRequired[str | None]

    status: NotRequired[Literal["draft", "published", "archived"]]
    """Public status of the listing: draft, published (visible) or archived (hidden). On creation, a listing is created as published, or as a draft when `is_online` is 0 and no status is sent."""

    supplier: NotRequired[User | None]
    """Vendor of the listing. Same value as `owner`, kept for compatibility: read `owner`."""

    owner: NotRequired[User]

    tags: NotRequired[list[ListingTag | int | str]]
    """Tags of the listing (the Listing tags app), in the order of the marketplace's list of tags. Read: one object per tag, offline tags included (`online` is false for them); an empty array when the app is off. Write: tag identifiers, tag terms, or the objects as read (their `id` is used); a single value on its own is accepted too. A term matches a tag whatever its case or accents, and so does the former term of a renamed tag; a term that matches no tag creates the tag, online at once. An identifier that matches no tag is ignored. On update, sending `tags` replaces all the tags of the listing, and an empty array removes them; omit the field to leave them untouched."""

    user: NotRequired[User | None]
    """Vendor of the listing. Same value as `owner`, kept for compatibility: read `owner`."""

    user_id: NotRequired[int]
    """Unique identifier of the vendor (user) who owns the listing. Required on creation."""

    title: NotRequired[str]
    """Title of the listing. Required on creation."""

    url: NotRequired[str]
    """Full URL of the listing page on your marketplace"""

    variants: NotRequired[list[VariantInput] | None]
    """Variants of the listing, null when there are none. On update, send the full list: each variant is matched to an existing one by `external_id`, then by `sku`; a variant with no match is created, and every existing variant missing from the list is deleted."""

    visibility: NotRequired[Literal["both", "catalog", "search", "none"]]
    """Where the listing is displayed: both (catalog and search), catalog (only the catalog), search (only search results) or none (not visible). Defaults to both on creation."""

    weight: NotRequired[str | float | None]

    weight_unit: NotRequired[str | None]

    metafields: NotRequired[dict[str, object] | None]
    """Metafields of the listing, grouped by namespace then by title"""

    next_date: NotRequired[str | None]
    """Date of the next availability, for listings that have one"""

    settings: NotRequired[dict[str, object]]
    """Settings the listing inherits from its order type, such as whether payment, shipping or stock are enabled"""

    audience: NotRequired[Literal["public", "pro", "both"]]
    """Who the listing is shown to: the public space, the pro space, or both"""

    cancellation_policy: NotRequired[dict[str, object] | None]
    """The cancellation terms the vendor set, when the listing's order type lets vendors set them; `null` otherwise"""

    has_variants: NotRequired[bool]
    """Whether the listing has variants"""

    media_videos: NotRequired[list[ListingInputMediaVideosItem] | None]
    """Videos of the listing, `null` when it has none"""

    options: NotRequired[list[ListingInputOptionsItem] | None]
    """The options the variants are made of (size, colour…), with their values; `null` without variants"""

    owner_hidden: NotRequired[bool]
    """Whether the listing is published anonymously: `owner`, `user` and `supplier` are then a stand-in, without id or link"""

    price_from: NotRequired[float | None]
    """The lowest price over the variants in stock, for a "from" price; the listing's price without variants"""

    properties: NotRequired[dict[str, object] | None]
    """Extra key/value properties of the listing, `null` when it has none"""

    public_price: NotRequired[str | float | float | None]
    """The public space's price of a listing shown at its trade price in the pro space, when higher; `null` everywhere else"""

    store: NotRequired[dict[str, object]]
    """Shop of the vendor that holds the item. Present only when your marketplace lets vendors manage several shops and the listing is assigned to one."""

    impact: NotRequired[dict[str, object]]
    """Estimated environmental impact of the listing. Present only when your marketplace has the Impact app and the listing has an estimate."""

    valid_until: NotRequired[str]
    """End of validity of the listing, as `YYYY-MM-DD HH:MM:SS`. Present only when set."""


class ListingInputAddress(TypedDict):
    location: NotRequired[str | None]

    city: NotRequired[str | None]

    state: NotRequired[str | None]

    country: NotRequired[str | None]


class ListingInputCategory(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    parent_id: NotRequired[int | None]

    title: NotRequired[str]

    slug: NotRequired[str]

    url: NotRequired[str]


class ListingInputLogisticCategory(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    title: NotRequired[str]


class ListingInputMediasItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    alt: NotRequired[str | None]

    position: NotRequired[int]

    media_type: NotRequired[str]

    src: NotRequired[str]


class ListingInputOrderType(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]

    title: NotRequired[str]

    transaction_type: NotRequired[str]

    enable_cart: NotRequired[bool]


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


class Metafield(TypedDict):
    """A custom value you attach to a resource, identified by its `namespace` and `title`."""

    namespace: str
    """Group the metafield belongs to"""

    title: str
    """Name of the metafield, unique within its namespace"""

    value: str
    """Value of the metafield. Usually a string; it can be returned as a number or a JSON value depending on how the metafield was defined."""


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


class OrderMessage(TypedDict):
    """A message exchanged between the customer and the vendor about an order."""

    id: NotRequired[int]
    """Message's unique identifier"""

    order_id: NotRequired[int]
    """Identifier of the order"""

    user_id: NotRequired[int]
    """Identifier of the user who wrote the message"""

    role: NotRequired[int]
    """Who wrote it: 1 the customer, 2 the vendor, 3 an administrator"""

    subject: NotRequired[str | None]

    content: NotRequired[str | None]

    created: NotRequired[str]


class PaymentGateway(TypedDict):
    """A payment provider set up on your marketplace."""

    id: NotRequired[int]

    object: NotRequired[str]
    """Returned when you retrieve one gateway, not in the list"""

    title: NotRequired[str]
    """Name of the gateway"""

    sandbox: NotRequired[bool | None]
    """Whether the gateway runs in test mode"""

    status: NotRequired[str | None]

    currency: NotRequired[str | None]

    statement_descriptor: NotRequired[str | None]
    """Text shown on the customers' bank statements"""

    min_transaction_size: NotRequired[str | None]
    """Smallest amount accepted"""

    max_transaction_size: NotRequired[str | None]
    """Largest amount accepted"""

    settings: NotRequired[dict[str, object] | None]
    """Options of the gateway"""

    created: NotRequired[str]


class SmartFees(TypedDict):
    fee_target: NotRequired[str]

    rule_title: NotRequired[str]

    fee_amount: NotRequired[str]
