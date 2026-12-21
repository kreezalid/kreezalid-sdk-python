# Generated from partners-api.yaml. Do not edit.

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
    "Category",
    "ErrorResponse",
    "Listing",
    "ListingShippingMethodsItem",
    "ListingCreateResult",
    "ListingInput",
    "ListingInputShippingMethodsItem",
    "Metafield",
    "Order",
    "OrderItem",
    "Payout",
    "ShippingRates",
    "Shippings",
    "ShippingsAddress",
    "SmartFees",
    "Store",
    "StorePhone",
    "StoreInput",
    "StoreInputPhone",
    "StoreOpeningHour",
    "StoreWriteResult",
    "User",
    "Variant",
    "VariantInput",
]


class AddOn(TypedDict):
    id: NotRequired[int]
    """AddOn's unique identifier"""

    object: NotRequired[str]

    listing_id: NotRequired[int]

    title: NotRequired[str]

    description: NotRequired[str]

    price: NotRequired[str | None]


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

    category: NotRequired[Category]

    category_id: NotRequired[int]
    """Category's unique identifier"""

    city: NotRequired[str | None]

    country: NotRequired[str | None]

    cover: NotRequired[str | None]

    currency: NotRequired[str]

    date_online: NotRequired[str]

    description: NotRequired[str | None]

    external_id: NotRequired[str | None]

    lat: NotRequired[str | None]

    lng: NotRequired[str | None]

    location: NotRequired[str | None]

    min_qty: NotRequired[float | None]

    medias: NotRequired[str]

    order_type_id: NotRequired[int]
    """Order type's unique identifier"""

    price: NotRequired[str | None]

    price_unit: NotRequired[int | None]

    price_with_currency: NotRequired[str]

    quantity: NotRequired[float | None]
    """Quantity available for sale"""

    quantity_selector: NotRequired[str | None]

    requires_shipping: NotRequired[bool]

    shipping_methods: NotRequired[list[ListingShippingMethodsItem]]

    slug: NotRequired[str | None]

    state: NotRequired[str | None]

    status: NotRequired[Literal["draft", "published", "archived"]]
    """Public status of the listing. Possible values: draft, published (visible), archived (hidden)."""

    store_id: NotRequired[int | None]
    """The store that holds this listing, by its `id` (as returned by GET /stores). The listing then shows at that store's address, and buyers are told where to collect it. Leave the field out entirely to keep whatever store it already had. To move the listing, send the store it moves TO: a listing already in a store CANNOT be taken out of one by sending an empty value, because attaching replaced its own address and there is none to fall back to — unpublish it instead. A store that is not one of yours is refused. Send either `store_id` or `store_external_id`, not both."""

    store_external_id: NotRequired[str | None]
    """Optional alternative to `store_id`: YOUR OWN code for the store, the `external_id` you gave it. Only usable for a store that has one. Same rules as `store_id`: leave it out to keep the current store, send the code of the store the listing moves to, an empty value cannot take a listing out of its store. Send either `store_id` or `store_external_id`, not both."""

    supplier: NotRequired[User]

    supplier_id: NotRequired[int]
    """Supplier's unique identifier"""

    tags: NotRequired[list[ListingTag | int | str]]
    """Tags of the listing (the Listing tags app), in the order of the marketplace's list of tags. Read: one object per tag, offline tags included (`online` is false for them: the marketplace has not accepted them yet, and they are not shown on the storefront); an empty array when the app is off. Write: tag identifiers, tag terms, or the objects as read (their `id` is used); a single value on its own is accepted too. A term matches a tag whatever its case or accents, and so does the former term of a renamed tag; a term that matches no tag creates the tag offline, until the marketplace accepts it. An identifier that matches no tag is ignored. On update, sending `tags` replaces all the tags of the listing, and an empty array removes them; omit the field to leave them untouched."""

    title: str

    url: NotRequired[str]

    variants: NotRequired[Variant]

    visibility: NotRequired[Literal["both", "catalog", "search", "none"]]
    """Defines where the listing is displayed. Possible values: both (visible in catalog and search), catalog (only catalog), search (only search results), none (not visible)."""

    weight: NotRequired[str | None]


class ListingShippingMethodsItem(TypedDict):
    id: NotRequired[int]

    carrier_alias: NotRequired[str]

    price: NotRequired[str]

    sort_priority: NotRequired[float]

    step_price: NotRequired[str]

    title: NotRequired[str]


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

    category: NotRequired[Category]

    category_id: NotRequired[int]
    """Category's unique identifier"""

    city: NotRequired[str | None]

    country: NotRequired[str | None]

    cover: NotRequired[str | None]

    currency: NotRequired[str]

    date_online: NotRequired[str]

    description: NotRequired[str | None]

    external_id: NotRequired[str | None]

    lat: NotRequired[str | float | None]

    lng: NotRequired[str | float | None]

    location: NotRequired[str | None]

    min_qty: NotRequired[float | None]

    medias: NotRequired[str]

    order_type_id: NotRequired[int]
    """Order type's unique identifier"""

    price: NotRequired[str | float | None]

    price_unit: NotRequired[int | None]

    price_with_currency: NotRequired[str]

    quantity: NotRequired[float | None]
    """Quantity available for sale"""

    quantity_selector: NotRequired[str | None]

    requires_shipping: NotRequired[bool]

    shipping_methods: NotRequired[list[ListingInputShippingMethodsItem]]

    slug: NotRequired[str | None]

    state: NotRequired[str | None]

    status: NotRequired[Literal["draft", "published", "archived"]]
    """Public status of the listing. Possible values: draft, published (visible), archived (hidden)."""

    store_id: NotRequired[int | None]
    """The store that holds this listing, by its `id` (as returned by GET /stores). The listing then shows at that store's address, and buyers are told where to collect it. Leave the field out entirely to keep whatever store it already had. To move the listing, send the store it moves TO: a listing already in a store CANNOT be taken out of one by sending an empty value, because attaching replaced its own address and there is none to fall back to — unpublish it instead. A store that is not one of yours is refused. Send either `store_id` or `store_external_id`, not both."""

    store_external_id: NotRequired[str | None]
    """Optional alternative to `store_id`: YOUR OWN code for the store, the `external_id` you gave it. Only usable for a store that has one. Same rules as `store_id`: leave it out to keep the current store, send the code of the store the listing moves to, an empty value cannot take a listing out of its store. Send either `store_id` or `store_external_id`, not both."""

    supplier: NotRequired[User]

    supplier_id: NotRequired[int]
    """Supplier's unique identifier"""

    tags: NotRequired[list[ListingTag | int | str]]
    """Tags of the listing (the Listing tags app), in the order of the marketplace's list of tags. Read: one object per tag, offline tags included (`online` is false for them: the marketplace has not accepted them yet, and they are not shown on the storefront); an empty array when the app is off. Write: tag identifiers, tag terms, or the objects as read (their `id` is used); a single value on its own is accepted too. A term matches a tag whatever its case or accents, and so does the former term of a renamed tag; a term that matches no tag creates the tag offline, until the marketplace accepts it. An identifier that matches no tag is ignored. On update, sending `tags` replaces all the tags of the listing, and an empty array removes them; omit the field to leave them untouched."""

    title: str

    url: NotRequired[str]

    variants: NotRequired[VariantInput]

    visibility: NotRequired[Literal["both", "catalog", "search", "none"]]
    """Defines where the listing is displayed. Possible values: both (visible in catalog and search), catalog (only catalog), search (only search results), none (not visible)."""

    weight: NotRequired[str | float | None]


class ListingInputShippingMethodsItem(TypedDict):
    id: NotRequired[int]

    carrier_alias: NotRequired[str]

    price: NotRequired[str | float]

    sort_priority: NotRequired[float]

    step_price: NotRequired[str | float]

    title: NotRequired[str]


class Metafield(TypedDict):
    namespace: NotRequired[str]

    title: NotRequired[str]

    value: NotRequired[str]

    value_type: NotRequired[str]


class Order(TypedDict):
    id: NotRequired[int]
    """Order's unique identifier"""

    object: NotRequired[str]

    number: NotRequired[str]

    order_number: NotRequired[str]

    amount: NotRequired[str]
    """Total amount of the order"""

    currency: NotRequired[str]

    amount_with_currency: NotRequired[str]
    """Total amount formatted with its currency"""

    status: NotRequired[str]

    refusal_reason: NotRequired[str]

    supplier: NotRequired[User]

    customer: NotRequired[User]

    checkout_message: NotRequired[str]

    customer_url: NotRequired[str]

    supplier_url: NotRequired[str]

    checkout_at: NotRequired[str]

    acceptance_deadline: NotRequired[int]
    """When the order is cancelled unless you accept it, as a Unix timestamp. Only present while the order is `new` and has an acceptance deadline."""

    fulfillment_status: NotRequired[Literal["started", "scheduled", "prepared", "shipped", "in_transit", "available", "delivered", "executed", "canceled", "error"]]

    shippings: NotRequired[Shippings]

    shipping_fees_destination: NotRequired[Literal["platform", "supplier"]]

    payout: NotRequired[Payout]

    smart_fees: NotRequired[list[SmartFees]]

    order_items: NotRequired[list[OrderItem]]


class OrderItem(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int]
    """Order item's unique identifier"""

    add_ons: NotRequired[list[object]]

    amount: NotRequired[str]
    """Total amount of the item"""

    configurable_options: NotRequired[list[object]]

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


class Payout(TypedDict):
    status: NotRequired[str]
    """The payout status depends on the payment provider of the marketplace"""

    amount: NotRequired[str | None]
    """Amount paid out to the vendor"""

    currency_code: NotRequired[str]
    """Three-letter ISO 4217 currency code, in lowercase"""

    requested_at: NotRequired[str]
    """The payout has been requested from the payment provider"""

    completed_at: NotRequired[str | None]
    """The payout has been submitted to the bank by the payment provider"""

    arrival_date: NotRequired[str | None]
    """Date of arrival of the funds in the bank account"""


class ShippingRates(TypedDict):
    id: NotRequired[int]
    """Shipping rate's unique identifier"""

    price: NotRequired[str]

    step_price: NotRequired[str]

    always_selected: NotRequired[bool]

    title: NotRequired[str]

    tracking_number: NotRequired[str | None]

    tracking_url: NotRequired[str | None]


class Shippings(TypedDict):
    id: NotRequired[int]

    amount: NotRequired[str]

    carrier: NotRequired[str]

    title: NotRequired[str]

    tracking_number: NotRequired[str]

    tracking_url: NotRequired[str]

    address: NotRequired[ShippingsAddress]


class ShippingsAddress(TypedDict):
    id: NotRequired[int]

    object: NotRequired[str]

    city: NotRequired[str]

    country: NotRequired[str]

    mobile: NotRequired[str]

    name: NotRequired[str]
    """First name and last name"""

    phone: NotRequired[str]

    postcode: NotRequired[str]

    state: NotRequired[str]

    street: NotRequired[str]

    street_option: NotRequired[str]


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


class User(TypedDict):
    id: NotRequired[int]
    """User's unique identifier"""

    object: NotRequired[str]

    account_type: NotRequired[Literal["individual", "company", "non-profit"]]

    external_id: NotRequired[str | None]

    address_city: NotRequired[str]

    address_country: NotRequired[str]

    address_line1: NotRequired[str | None]

    address_line2: NotRequired[str | None]

    address_state: NotRequired[str | None]

    address_zipcode: NotRequired[str | None]

    attributes: NotRequired[list[object] | None]

    avatar: NotRequired[str | None]
    """Absolute URL of the profile image"""

    business_name: NotRequired[str | None]
    """Company or organization name"""

    can_post_listing: NotRequired[bool]

    created: NotRequired[str]

    email: str

    first_name: NotRequired[str | None]

    group: NotRequired[list[Group]]

    last_name: NotRequired[str]

    locale: NotRequired[str | None]

    note: NotRequired[int]
    """Average note based on reviews"""

    phone_country_number: NotRequired[str | None]

    phone_number: NotRequired[str | None]

    profile_url: NotRequired[str]

    public_name: NotRequired[str]

    status: NotRequired[Literal["enabled", "disabled"]]
    """Account status. Possible values are "enabled2" or "disabled\""""

    store_id: NotRequired[int | None]

    review_count: NotRequired[int]

    timezone: NotRequired[str]

    username: NotRequired[str | None]


class Variant(TypedDict):
    id: NotRequired[int]
    """Variant's unique identifier"""

    object: NotRequired[str]

    external_id: NotRequired[str | None]

    listing_id: NotRequired[int]

    price: NotRequired[str | None]

    price_unit: NotRequired[float | None]

    quantity: NotRequired[str | None]
    """The quantity of the variant that is available for sale, with four decimal places"""

    sort_priority: NotRequired[float | None]
    """Sorts the variants with the lowest number first. Negative numbers are allowed."""

    sku: NotRequired[str | None]

    title: str

    weight: NotRequired[str | None]


class VariantInput(TypedDict):
    id: NotRequired[int]
    """Variant's unique identifier"""

    object: NotRequired[str]

    external_id: NotRequired[str | None]

    listing_id: NotRequired[int]

    price: NotRequired[str | float | None]

    price_unit: NotRequired[float | None]

    quantity: NotRequired[str | float | None]
    """The quantity of the variant that is available for sale, with four decimal places"""

    sort_priority: NotRequired[float | None]
    """Sorts the variants with the lowest number first. Negative numbers are allowed."""

    sku: NotRequired[str | None]

    title: str

    weight: NotRequired[str | float | None]
