# Generated from admin-api.yaml. Do not edit.

from __future__ import annotations

from typing import Literal, TypedDict

from .._compat import NotRequired
from ..shared import AttributeValueError, Group, ListingTag, Pagination

__all__ = [
    "AttributeValueError",
    "Group",
    "ListingTag",
    "Pagination",
    "AddOn",
    "AddOnInput",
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
    "ListingInput",
    "ListingInputAddress",
    "ListingInputCategory",
    "ListingInputLogisticCategory",
    "ListingInputMediasItem",
    "ListingInputOrderType",
    "ListingInputShippingMethodsItem",
    "Metafield",
    "Order",
    "OrderBillingAddress",
    "OrderItem",
    "OrderMessage",
    "PaymentGateway",
    "Payout",
    "ShippingRates",
    "Shippings",
    "ShippingsAddress",
    "SmartFees",
    "User",
    "UserCompany",
    "Variant",
    "VariantInput",
]


class AddOn(TypedDict):
    """An extra product or service a buyer can add to a listing, such as gift wrapping or an extended warranty."""

    id: NotRequired[int]
    """Add-on's unique identifier"""

    object: NotRequired[str]

    listing_id: NotRequired[int]
    """Unique identifier of the listing the add-on belongs to"""

    title: NotRequired[str]

    description: NotRequired[str]

    price: NotRequired[str | None]
    """Price of the add-on, with two decimal places"""


class AddOnInput(TypedDict):
    """An extra product or service a buyer can add to a listing, such as gift wrapping or an extended warranty."""

    id: NotRequired[int]
    """Add-on's unique identifier"""

    object: NotRequired[str]

    listing_id: NotRequired[int]
    """Unique identifier of the listing the add-on belongs to"""

    title: NotRequired[str]

    description: NotRequired[str]

    price: NotRequired[str | float | None]
    """Price of the add-on, with two decimal places"""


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

    created_at: NotRequired[str]
    """Collection creation date"""

    updated_at: NotRequired[str]
    """Date of last update"""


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

    created_at: NotRequired[str]
    """Collection creation date"""

    updated_at: NotRequired[str]
    """Date of last update"""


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
    """Vendor of the listing. Same value as `owner` and `user`; kept for compatibility."""

    owner: NotRequired[User]

    tags: NotRequired[list[ListingTag | int | str]]
    """Tags of the listing (the Listing tags app), in the order of the marketplace's list of tags. Read: one object per tag, offline tags included (`online` is false for them); an empty array when the app is off. Write: tag identifiers, tag terms, or the objects as read (their `id` is used); a single value on its own is accepted too. A term matches a tag whatever its case or accents, and so does the former term of a renamed tag; a term that matches no tag creates the tag, online at once. An identifier that matches no tag is ignored. On update, sending `tags` replaces all the tags of the listing, and an empty array removes them; omit the field to leave them untouched."""

    user: NotRequired[User | None]
    """Vendor of the listing. Same value as `owner`."""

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

    carrier_alias: NotRequired[str]

    price: NotRequired[str]

    sort_priority: NotRequired[float]

    step_price: NotRequired[str]

    title: NotRequired[str]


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
    """Vendor of the listing. Same value as `owner` and `user`; kept for compatibility."""

    owner: NotRequired[User]

    tags: NotRequired[list[ListingTag | int | str]]
    """Tags of the listing (the Listing tags app), in the order of the marketplace's list of tags. Read: one object per tag, offline tags included (`online` is false for them); an empty array when the app is off. Write: tag identifiers, tag terms, or the objects as read (their `id` is used); a single value on its own is accepted too. A term matches a tag whatever its case or accents, and so does the former term of a renamed tag; a term that matches no tag creates the tag, online at once. An identifier that matches no tag is ignored. On update, sending `tags` replaces all the tags of the listing, and an empty array removes them; omit the field to leave them untouched."""

    user: NotRequired[User | None]
    """Vendor of the listing. Same value as `owner`."""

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

    carrier_alias: NotRequired[str]

    price: NotRequired[str | float]

    sort_priority: NotRequired[float]

    step_price: NotRequired[str | float]

    title: NotRequired[str]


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

    supplier: NotRequired[User]

    customer: NotRequired[User]

    checkout_message: NotRequired[str | None]
    """Message the customer left at checkout"""

    customer_url: NotRequired[str]

    supplier_url: NotRequired[str]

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

    metafields: NotRequired[list[Metafield] | None]
    """The order's metafields; null when it has none"""

    store: NotRequired[dict[str, object]]
    """The shop the order is collected from, when all its items come from one shop. Absent otherwise."""

    fulfillment_status: NotRequired[Literal["started", "scheduled", "prepared", "shipped", "in_transit", "available", "delivered", "executed", "canceled", "error"]]

    shippings: NotRequired[Shippings]

    shipping_fees_destination: NotRequired[Literal["platform", "supplier", ""]]
    """Who receives the shipping fees; empty when the order does not require shipping"""

    payout: NotRequired[Payout]

    smart_fees: NotRequired[list[SmartFees]]
    """Fees applied to the order. Absent when there are none."""

    order_items: NotRequired[list[OrderItem]]
    """The items of the order. Absent when it has none."""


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


class OrderItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]
    """Order item's unique identifier"""

    add_ons: NotRequired[list[object]]

    amount: NotRequired[str]
    """Total amount of the item"""

    options: NotRequired[list[object]]
    """Options chosen for the item"""

    currency: NotRequired[str]

    downloadable_assets: NotRequired[list[object]]

    listing: NotRequired[Listing]

    listing_id: NotRequired[int]

    listing_image: NotRequired[str]

    listing_sku: NotRequired[str]

    listing_title: NotRequired[str]

    listing_unit_price: NotRequired[str]

    custom_unit_price: NotRequired[str | None]
    """Unit price charged for this item when it differs from the listing's"""

    listing_weight: NotRequired[str]

    qty: NotRequired[float]

    token: NotRequired[str]

    properties: NotRequired[list[object]]

    status: NotRequired[str]
    """Status of the item; `new` until the vendor handles it"""

    refusal_reason: NotRequired[str | None]
    """Why the vendor declined the item"""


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


class Payout(TypedDict):
    status: NotRequired[Literal["not_available", "success"]]
    """`success` once an amount has been paid out to the vendor, `not_available` otherwise"""

    amount: NotRequired[str | None]
    """Amount paid out to the vendor"""

    amount_with_currency: NotRequired[str]
    """Amount paid out, formatted with its currency"""

    requested_at: NotRequired[int | None]
    """When the payout was requested from the payment provider, as a Unix timestamp"""

    completed_at: NotRequired[int | None]
    """When the payment provider sent the payout to the bank, as a Unix timestamp"""

    arrival_date: NotRequired[int | None]
    """When the funds reach the bank account, as a Unix timestamp"""


class ShippingRates(TypedDict):
    """A shipping rate customers can choose at checkout."""

    id: NotRequired[int]
    """Shipping rate's unique identifier"""

    object: NotRequired[str]

    title: NotRequired[str | None]
    """Name shown to customers"""

    description: NotRequired[str | None]
    """Short description"""

    details_in_cart: NotRequired[str | None]
    """Details shown in the cart"""

    price: NotRequired[str | None]
    """Price of the shipping"""

    step_price: NotRequired[str | None]
    """Price added for each additional item"""

    always_selected: NotRequired[bool | None]
    """Whether the rate is selected by default"""

    is_online: NotRequired[bool | None]
    """Whether the rate is offered"""

    pickup_delivery: NotRequired[bool | None]
    """Whether the customer collects the order in person, so that no shipping address is needed"""

    shipping_fees_paid_out_to_supplier: NotRequired[bool | None]
    """Whether the shipping fees are paid out to the vendor (otherwise they go to the marketplace)"""

    apply_to_all_countries: NotRequired[bool | None]
    """Whether the rate applies to every country"""

    restricted_countries: NotRequired[list[str] | None]
    """Countries the rate is restricted to, when it does not apply to every country"""

    carrier_alias: NotRequired[str | None]
    """Identifier of the carrier"""

    tracking_number_pattern: NotRequired[str | None]
    """Expected format of the tracking numbers"""

    tracking_url: NotRequired[str | None]
    """Tracking URL of the carrier"""

    sort_priority: NotRequired[int | None]
    """Position of the rate in lists, lowest first"""

    external_id: NotRequired[str | None]
    """Your own identifier for this rate"""


class Shippings(TypedDict):
    id: NotRequired[int]

    amount: NotRequired[str]

    carrier: NotRequired[str]

    title: NotRequired[str]

    tracking_number: NotRequired[str]

    tracking_url: NotRequired[str | None]
    """Tracking URL of the parcel, or the tracking number when there is no URL"""

    pickup_details: NotRequired[str | None]
    """Details of the pickup point chosen by the customer, as HTML, when the carrier uses pickup points"""

    pickup_id: NotRequired[str | None]
    """Identifier of the pickup point chosen by the customer"""

    address: NotRequired[ShippingsAddress]


class ShippingsAddress(TypedDict):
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


class SmartFees(TypedDict):
    fee_target: NotRequired[str]

    rule_title: NotRequired[str]

    fee_amount: NotRequired[str]


class User(TypedDict):
    """A member of your marketplace, customer or vendor, as the Admin API returns it."""

    id: NotRequired[int]
    """User's unique identifier"""

    object: NotRequired[str]

    external_id: NotRequired[str | None]
    """Your own identifier for this user"""

    account_type: NotRequired[Literal["individual", "company", "non_profit", "soletrader"] | None]

    address_city: NotRequired[str | None]

    address_country: NotRequired[str | None]
    """Two-letter country code"""

    address_line1: NotRequired[str | None]

    address_line2: NotRequired[str | None]

    address_state: NotRequired[str | None]

    address_zipcode: NotRequired[str | None]

    attributes: NotRequired[dict[str, object] | None]
    """Values of the user's custom profile fields"""

    avatar: NotRequired[str | None]
    """Absolute URL of the profile image"""

    birthday: NotRequired[str | None]

    business_name: NotRequired[str | None]
    """Company or organization name"""

    can_post_listing: NotRequired[bool]
    """Whether the user's group may publish listings"""

    is_onboarding: NotRequired[bool]
    """Whether the user's group goes through onboarding"""

    company: NotRequired[UserCompany]
    """Company details. Absent when `account_type` is `individual`."""

    created_at: NotRequired[str]
    """Sign-up date, `YYYY-MM-DD HH:MM:SS`"""

    email: NotRequired[str]

    first_name: NotRequired[str | None]

    group: NotRequired[Group]

    group_id: NotRequired[int]
    """Identifier of the user's group. Deprecated in responses: read `group.id`."""

    lang: NotRequired[str | None]
    """Language code"""

    last_name: NotRequired[str | None]

    listing_count: NotRequired[int | None]
    """Number of the user's listings"""

    listing_count_any_status: NotRequired[int]
    """Number of the user's listings, whatever their status"""

    locale: NotRequired[str | None]
    """Same value as `lang`"""

    metafields: NotRequired[list[Metafield] | None]
    """The user's metafields, when they are loaded; null otherwise"""

    nationality: NotRequired[str | None]
    """Two-letter country code"""

    average_rating: NotRequired[float | None]
    """Average rating from the reviews the user received"""

    phone_country_code: NotRequired[str | None]

    phone_number: NotRequired[str | None]

    profile_url: NotRequired[str | None]
    """Absolute URL of the user's public profile"""

    public_name: NotRequired[str]
    """Name shown publicly, following your display settings"""

    status: NotRequired[Literal["enabled", "disabled", "unknown"]]
    """Account status"""

    identity_status: NotRequired[Literal["not_completed", "completed"] | None]
    """Whether the user completed their identity details"""

    review_count: NotRequired[int | None]
    """Number of reviews the user received"""

    timezone: NotRequired[str | None]

    username: NotRequired[str | None]


class UserCompany(TypedDict):
    object: NotRequired[str]

    address_line1: NotRequired[str | None]

    address_line2: NotRequired[str | None]

    address_city: NotRequired[str | None]

    address_country: NotRequired[str | None]

    address_state: NotRequired[str | None]

    address_zipcode: NotRequired[str | None]

    name: NotRequired[str | None]

    number: NotRequired[str | None]
    """Company registration number"""

    website_url: NotRequired[str | None]


class Variant(TypedDict):
    """A version of a listing that differs by size, color or any other characteristic, with its own price, SKU and stock."""

    id: NotRequired[int]
    """Variant's unique identifier"""

    object: NotRequired[str]

    external_id: NotRequired[str | None]
    """Your own reference for the variant"""

    listing_id: NotRequired[int]
    """Unique identifier of the listing the variant belongs to"""

    price: NotRequired[str | None]

    price_unit: NotRequired[int | None]

    quantity: NotRequired[str | None]
    """The quantity of the variant that is available for sale, with four decimal places"""

    sort_priority: NotRequired[float | None]
    """Sorts the variants with the lowest number first. Negative numbers are allowed."""

    sku: NotRequired[str | None]

    title: str

    weight: NotRequired[str | None]

    cover_id: NotRequired[int | None]
    """Unique identifier of the listing image used for this variant"""


class VariantInput(TypedDict):
    """A version of a listing that differs by size, color or any other characteristic, with its own price, SKU and stock."""

    id: NotRequired[int]
    """Variant's unique identifier"""

    object: NotRequired[str]

    external_id: NotRequired[str | None]
    """Your own reference for the variant"""

    listing_id: NotRequired[int]
    """Unique identifier of the listing the variant belongs to"""

    price: NotRequired[str | float | None]

    price_unit: NotRequired[int | None]

    quantity: NotRequired[str | float | None]
    """The quantity of the variant that is available for sale, with four decimal places"""

    sort_priority: NotRequired[float | None]
    """Sorts the variants with the lowest number first. Negative numbers are allowed."""

    sku: NotRequired[str | None]

    title: str

    weight: NotRequired[str | float | None]

    cover_id: NotRequired[int | None]
    """Unique identifier of the listing image used for this variant"""
