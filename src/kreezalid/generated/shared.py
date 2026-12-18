# Generated from front-api.yaml, admin-api.yaml and partners-api.yaml. Do not edit.

from __future__ import annotations

from typing import Literal, TypedDict

from ._compat import NotRequired

__all__ = ["AttributeValueError", "Group", "ListingTag", "Pagination"]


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

    id: NotRequired[int]
    """Group's unique identifier"""

    name: NotRequired[str]

    alias: NotRequired[str]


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
