# Generated from front-api.yaml, admin-api.yaml and partners-api.yaml. Do not edit.

from __future__ import annotations

from typing import Literal, TypedDict

from ._compat import NotRequired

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
    "ShippingsAddress",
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

    description: NotRequired[str | None]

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

    description: NotRequired[str | None]

    price: NotRequired[str | float | None]
    """Price of the add-on, with two decimal places"""


class AttributeValueError(TypedDict):
    """An attribute value that refused the listing."""

    code: NotRequired[Literal["unknown_option", "option_not_added", "_required"]]
    """`unknown_option`: the value is not an option of the attribute, and the attribute refuses such values. `option_not_added`: the attribute adds such values to its options, but this one could not be added. `_required`: the attribute is required in the listing's category and has no value."""

    attribute: NotRequired[str]
    """Alias of the attribute."""

    value: NotRequired[str | None]
    """The value sent, null for a required attribute without value."""

    message: NotRequired[str]

    closest: NotRequired[str | None]
    """Title of the option nearest to the value, when one is near enough to be a likely typo."""


class Group(TypedDict):
    object: NotRequired[str]

    id: NotRequired[int | None]
    """Group's unique identifier, `null` for a member without a group"""

    name: NotRequired[str | None]

    alias: NotRequired[str | None]


class ListingTag(TypedDict):
    """A tag carried by a listing."""

    id: NotRequired[int]
    """Unique identifier of the tag."""

    term: NotRequired[str]
    """The tag's name."""

    slug: NotRequired[str | None]
    """The tag's slug, null for an older tag that has none."""

    online: NotRequired[bool]
    """Whether the tag is online. An offline tag is not shown on the storefront."""


class OrderAddOn(TypedDict):
    """An add-on of an order item."""

    object: NotRequired[Literal["AddOn", "AdminAddOn"]]

    title: NotRequired[str | None]

    qty: NotRequired[str]

    unit_price: NotRequired[str]

    amount: NotRequired[float]
    """`qty` times `unit_price`"""

    currency: NotRequired[str | None]


class Pagination(TypedDict):
    """Paging information, added next to the results of a paginated list. Request another page with the `page` query parameter and change the page size with `limit` (at most 100)."""

    totalResultsCount: NotRequired[int]
    """Number of results across all pages."""

    currentPage: NotRequired[int]
    """Number of the page returned, starting at 1."""

    nextPage: NotRequired[bool]
    """Whether a next page exists."""

    prevPage: NotRequired[bool]
    """Whether a previous page exists."""

    resultOnPageCount: NotRequired[int]
    """Number of results on this page."""

    pageCount: NotRequired[int]
    """Number of pages."""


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
    id: NotRequired[int | None]
    """Identifier of the shipping method"""

    amount: NotRequired[str | None]

    carrier: NotRequired[str | None]
    """Carrier of the shipping method"""

    title: NotRequired[str | None]
    """Name of the shipping method"""

    tracking_number: NotRequired[str | None]
    """Tracking number of the parcel, `null` until the vendor sets it"""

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


class User(TypedDict):
    """A member of your marketplace, customer or vendor, as the API returns it."""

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

    can_post_listing: NotRequired[bool | None]
    """Whether the user's group may publish listings; `false` without a group"""

    is_onboarding: NotRequired[bool | None]
    """Whether the user's group goes through onboarding; `false` without a group"""

    company: NotRequired[UserCompany]
    """Company details. Absent when `account_type` is `individual`."""

    created_at: NotRequired[str | None]
    """Sign-up date, `YYYY-MM-DD HH:MM:SS`"""

    email: NotRequired[str]

    first_name: NotRequired[str | None]

    group: NotRequired[Group]

    group_id: NotRequired[int | None]
    """Identifier of the user's group, `null` without a group. Deprecated in responses: read `group.id`."""

    key: NotRequired[str | None]
    """Key of the user's public profile, as in its address `/s/{key}/{name}`: what the Front API's member routes take. `null` for a user without a public profile."""

    lang: NotRequired[str | None]
    """Language code"""

    last_name: NotRequired[str | None]

    listing_count: NotRequired[int | None]
    """Number of the user's listings"""

    listing_count_any_status: NotRequired[int]
    """Number of the user's listings, whatever their status"""

    locale: NotRequired[str | None]
    """Same value as `lang`"""

    metafields: NotRequired[dict[str, dict[str, object]] | None]
    """The user's metafields, grouped by namespace then keyed by title, when they are loaded; `null` otherwise"""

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

    barcode: NotRequired[str | None]
    """Barcode of the variant (EAN, UPC…)"""

    inventory_policy: NotRequired[Literal["deny", "continue"]]
    """Whether the variant can still be bought once out of stock: `deny` (no, the default) or `continue` (yes)"""

    options: NotRequired[list[str]]
    """The variant's value of each of the listing's options, in option order. Only in the `variants` of a listing."""

    option_value_ids: NotRequired[list[int]]
    """Identifiers of the option values the variant is made of. Only in the `variants` of a listing."""

    available: NotRequired[bool]
    """Whether the variant can be bought now. Only in the `variants` of a listing."""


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

    barcode: NotRequired[str | None]
    """Barcode of the variant (EAN, UPC…)"""

    inventory_policy: NotRequired[Literal["deny", "continue"]]
    """Whether the variant can still be bought once out of stock: `deny` (no, the default) or `continue` (yes)"""

    options: NotRequired[list[str]]
    """The variant's value of each of the listing's options, in option order. Only in the `variants` of a listing."""

    option_value_ids: NotRequired[list[int]]
    """Identifiers of the option values the variant is made of. Only in the `variants` of a listing."""

    available: NotRequired[bool]
    """Whether the variant can be bought now. Only in the `variants` of a listing."""
