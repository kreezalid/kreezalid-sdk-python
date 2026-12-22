# Generated from front-api.yaml. Do not edit.

from __future__ import annotations

import builtins as _builtins
from collections.abc import Iterator as _Iterator
from typing import Literal, cast as _cast

from ..._core import operation as _op
from .models import (
    AuthTokens,
    Cart,
    CartShippingRate,
    CatalogListing,
    Category,
    Checkout,
    CheckoutAddress,
    Listing,
    ListingAsset,
    ListingAttachment,
    ListingAttribute,
    Order,
    OrderAttachment,
    OrderMessage,
    OrderTransaction,
    Pagination,
    RelatedListing,
    Review,
    User,
    WishlistItem,
)
from .types import (
    AccountActivateBody,
    AccountChangePasswordBody,
    AccountCreateBody,
    AccountEmailExistsBody,
    AccountRequestPasswordResetBody,
    AccountResetPasswordBody,
    AccountUpdateBody,
    AuthLoginBody,
    AuthMeResult,
    AuthRefreshBody,
    CartsAddItemBody,
    CartsListItem,
    CartsSetShippingMethodBody,
    CartsUpdateItemBody,
    CatalogSearchResult,
    CheckoutAddressesCreateBody,
    CheckoutAddressesUpdateBody,
    CheckoutConfirmBody,
    CheckoutStartBody,
    DirectoriesGetResult,
    ListingsCreateBody,
    ListingsCreateResult,
    ListingsUpdateBody,
    ListingsUpdateResult,
    OrdersAddAttachmentBody,
    OrdersSendMessageBody,
    OrdersUpdateBody,
    WishlistAddBody,
)

__all__ = [
    "FrontApi",
    "FrontAccount",
    "FrontAuth",
    "FrontCarts",
    "FrontCatalog",
    "FrontCategories",
    "FrontCheckout",
    "FrontCheckoutAddresses",
    "FrontDirectories",
    "FrontListings",
    "FrontOrders",
    "FrontReviews",
    "FrontWishlist",
]


BASE_PATH = "/front_api/v1"
"""Where the Front API answers on a marketplace's address."""

VERSION = "1.0"


class FrontApi:
    """The operations of the Front API, by group. The client adds the base address and the credentials."""

    def __init__(self, caller: _op.Caller) -> None:
        self.account = FrontAccount(caller)
        self.auth = FrontAuth(caller)
        self.carts = FrontCarts(caller)
        self.catalog = FrontCatalog(caller)
        self.categories = FrontCategories(caller)
        self.checkout = FrontCheckout(caller)
        self.checkout_addresses = FrontCheckoutAddresses(caller)
        self.directories = FrontDirectories(caller)
        self.listings = FrontListings(caller)
        self.orders = FrontOrders(caller)
        self.reviews = FrontReviews(caller)
        self.wishlist = FrontWishlist(caller)


class FrontAccount:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def activate(
        self,
        body: AccountActivateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> None:
        """Activate an account

        Activates a member account with the token of the confirmation link emailed by `POST /account/create`, on a marketplace that requires email confirmation. A token works once and is valid for 7 days. The member is not signed in: sign in afterwards with `POST /auth/login`. A welcome email is sent, as on the marketplace's own page.
        """
        self._caller.call(
            _op.Call(
                operation="activateAccount",
                method="POST",
                path="/account/activate",
                auth="none",
                body=body,
            ),
            options,
        )

    def change_password(
        self,
        body: AccountChangePasswordBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> None:
        """Change the signed-in member's password

        Replaces the signed-in member's password with the one you send, once `current_password` matches the password in force. The access tokens issued before are revoked, and the member is signed out of the storefront.
        """
        self._caller.call(
            _op.Call(
                operation="changePassword",
                method="POST",
                path="/account/change-password",
                auth="required",
                body=body,
            ),
            options,
        )

    def create(
        self,
        body: AccountCreateBody,
        *,
        no_confirmation_email: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> User:
        """Create a member account

        Registers a new member with an email address and a password, then sends a welcome email. When the marketplace requires email confirmation, the account stays inactive (and cannot sign in) until the member opens the confirmation link sent by email. When the request carries a storefront key whose site address the marketplace set (Settings › API › Front API), that link leads to `<site>/activate-account?token=…` on your site, which sends the token to `POST /account/activate`; otherwise to the marketplace's own page. Accounts registered with an email domain the marketplace refuses are created blocked. Send `group_id` to choose the member group; without `account_type`, it is derived from the group (`individual` by default). Only the fields below are written: any other field is ignored. Sign in afterwards with `POST /auth/login`: this endpoint does not return a token. It only works for a visitor who is not signed in: a request that already carries a valid token or session is refused with `403` (`signed_in`).
        """
        response = self._caller.call(
            _op.Call(
                operation="createAccount",
                method="POST",
                path="/account/create",
                auth="none",
                body=body,
                query={"no-confirmation-email": no_confirmation_email},
            ),
            options,
        )
        return _cast('User', _op.field(response, "user"))

    def email_exists(
        self,
        body: AccountEmailExistsBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> bool:
        """Check whether an email address is registered

        Tells whether an account already uses this email address, for instance before showing a sign-in or a sign-up form. It only works for a visitor who is not signed in: a request that already carries a valid token or session is refused with `403` (`signed_in`).
        """
        response = self._caller.call(
            _op.Call(
                operation="checkEmailExists",
                method="POST",
                path="/account/email-exist",
                auth="none",
                body=body,
            ),
            options,
        )
        return _cast('bool', _op.field(response, "exists"))

    def request_password_reset(
        self,
        body: AccountRequestPasswordResetBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> None:
        """Request a password reset

        Emails the member a link to choose a new password. The link carries a single-use token, valid for one hour, to send to `POST /account/reset-password`. When the request carries a storefront key whose site address the marketplace set (Settings › API › Front API), the link leads to `<site>/reset-password?token=…&email=…` on your site; otherwise to the marketplace's own page. It only works for a visitor who is not signed in: a request that already carries a valid token or session is refused with `403` (`signed_in`).
        """
        self._caller.call(
            _op.Call(
                operation="requestPasswordReset",
                method="POST",
                path="/account/forgot-password",
                auth="none",
                body=body,
            ),
            options,
        )

    def reset_password(
        self,
        body: AccountResetPasswordBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> None:
        """Reset a forgotten password

        Sets a new password with the token from the reset link emailed by `POST /account/forgot-password`. A token works once. It only works for a visitor who is not signed in: a request that already carries a valid token or session is refused with `403` (`signed_in`).
        """
        self._caller.call(
            _op.Call(
                operation="resetPassword",
                method="POST",
                path="/account/reset-password",
                auth="none",
                body=body,
            ),
            options,
        )

    def update(self, body: AccountUpdateBody, *, options: _op.RequestOptions | None = None) -> User:
        """Update the signed-in member's profile

        Updates the fields you send on the signed-in member's profile; the others are left unchanged. Only the fields listed below are accepted: any other field (including `password`, see `POST /account/change-password`) rejects the whole request with `400`. The response is the profile as saved.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateAccount",
                method="PATCH",
                path="/account/update",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('User', _op.field(response, "user"))


class FrontAuth:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def login(
        self,
        body: AuthLoginBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> AuthTokens:
        """Sign in

        Checks a member's email address and password and returns an access token and a refresh token. Send the access token as `Authorization: Bearer <token>` on the following requests: it is valid for one hour (`expires_in`, in seconds). Before it expires, or when a request answers `401` (`invalid_token`), get a new pair from `POST /auth/refresh` with the refresh token. Signing out and changing the password revoke both. Only active, non-blocked accounts can sign in; any other account is answered like an unknown email address. This endpoint only works for a visitor who is not signed in: a request that already carries a valid token or session is refused with `403` (`signed_in`).
        """
        response = self._caller.call(
            _op.Call(
                operation="login",
                method="POST",
                path="/auth/login",
                auth="none",
                body=body,
            ),
            options,
        )
        return _cast('AuthTokens', response)

    def logout(self, *, options: _op.RequestOptions | None = None) -> None:
        """Sign out

        Ends the member's server-side session and revokes every access token and every refresh token of the member issued until now, on all their devices. Delete the tokens from your app as well.
        """
        self._caller.call(
            _op.Call(
                operation="logout",
                method="DELETE",
                path="/auth/logout",
                auth="required",
            ),
            options,
        )

    def me(self, *, options: _op.RequestOptions | None = None) -> AuthMeResult:
        """Get the signed-in member

        Returns the profile of the member the access token (or the session) belongs to.
        """
        response = self._caller.call(
            _op.Call(
                operation="getMe",
                method="GET",
                path="/auth/me",
                auth="required",
            ),
            options,
        )
        return _cast('AuthMeResult', response)

    def refresh(
        self,
        body: AuthRefreshBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> AuthTokens:
        """Refresh the access token

        Exchanges a refresh token for a new access token and a new refresh token, so the member stays signed in without typing their password again. A refresh token serves once: keep the new one. A refresh token presented again more than 30 seconds after it served ends the sign-in it belongs to, on every copy of it, and the member signs in again. Within those 30 seconds it is answered with another pair of the same sign-in: the requests a server-rendered front sends at the same time can all renew the token. It is valid for 30 days from the moment it is issued; signing out and changing the password revoke it. The access token that just expired may be sent along or not: it is ignored.
        """
        response = self._caller.call(
            _op.Call(
                operation="refreshToken",
                method="POST",
                path="/auth/refresh",
                auth="none",
                body=body,
            ),
            options,
        )
        return _cast('AuthTokens', response)


class FrontCarts:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def add_item(
        self,
        url_key: str,
        /,
        body: CartsAddItemBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> Cart:
        """Add a listing to a cart

        Adds a published, approved listing to the cart, in the order of its vendor in this cart (the order is created when needed). Adding the same listing again with the same options, properties, variants and offer adds to the quantity of the existing item; any difference creates a separate item. The listing's available quantity is not checked. Works without a token for a guest cart; a member's cart only accepts that member's token. When you send a token and the cart is a guest cart, the cart (and the guest's other carts and orders) is attached to the signed-in member first.
        """
        response = self._caller.call(
            _op.Call(
                operation="addCartItem",
                method="POST",
                path=f"/carts/{_op.segment(url_key)}",
                auth="optional",
                body=body,
            ),
            options,
        )
        return _cast('Cart', _op.field(response, "cart"))

    def create(self, *, options: _op.RequestOptions | None = None) -> Cart:
        """Create a cart

        Creates an empty, open cart in the marketplace's currency and returns its `url_key`, which addresses the cart in every other cart endpoint. With a token, the cart belongs to the signed-in member. Without one, it is a guest cart: anyone holding its `url_key` can use it, so keep the key private to the visitor. Send no request body: any field is refused.
        """
        response = self._caller.call(
            _op.Call(
                operation="createCart",
                method="POST",
                path="/carts",
                auth="optional",
            ),
            options,
        )
        return _cast('Cart', _op.field(response, "cart"))

    def get(self, url_key: str, /, *, options: _op.RequestOptions | None = None) -> Cart:
        """Retrieve a cart and its content

        Returns the cart with its orders, their items and the cart's amounts. Works without a token for a guest cart. A cart that belongs to a member can only be read with that member's token. When you send a token and the cart is a guest cart, the cart (and the guest's other carts and orders) is attached to the signed-in member first.
        """
        response = self._caller.call(
            _op.Call(
                operation="getCart",
                method="GET",
                path=f"/carts/{_op.segment(url_key)}",
                auth="optional",
            ),
            options,
        )
        return _cast('Cart', _op.field(response, "cart"))

    def list(self, *, options: _op.RequestOptions | None = None) -> _builtins.list[CartsListItem]:
        """List the signed-in member's carts

        Returns every cart the signed-in member owns, whatever its state (closed carts included), without its content. A cart that has no key yet, which no route can open, is left out. To get a cart's orders, items and amounts, call GET /carts/{url_key}. The list is not paginated.
        """
        response = self._caller.call(
            _op.Call(
                operation="listCarts",
                method="GET",
                path="/carts",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[CartsListItem]', _op.field(response, "carts"))

    def list_shipping_methods(
        self,
        url_key: str,
        order_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[CartShippingRate]:
        """List the shipping options of a cart's order

        Returns the shipping options the buyer can choose for one order of the cart that is not checked out yet, with the amount each would cost for that order. When the order's items belong to a logistic category, the options are the rates set for that category. Requires a token; a member's cart only accepts that member's token. When you send a token and the cart is a guest cart, the cart (and the guest's other carts and orders) is attached to the signed-in member first.
        """
        response = self._caller.call(
            _op.Call(
                operation="listCartShippingMethods",
                method="GET",
                path=f"/carts/{_op.segment(url_key)}/orders/{_op.segment(order_id)}/available-shipping-methods",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[CartShippingRate]', _op.field(response, "shipping_rates"))

    def listing_quantity(
        self,
        url_key: str,
        listing_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> int:
        """Get how many units of a listing a cart holds

        Returns the total quantity of a listing across all the cart's items (every option and variant combined). Works without a token for a guest cart; a member's cart only accepts that member's token. When you send a token and the cart is a guest cart, the cart (and the guest's other carts and orders) is attached to the signed-in member first.
        """
        response = self._caller.call(
            _op.Call(
                operation="getCartListingQuantity",
                method="GET",
                path=f"/carts/{_op.segment(url_key)}/listings/{_op.segment(listing_id)}/quantity",
                auth="optional",
            ),
            options,
        )
        return _cast('int', _op.field(response, "quantity"))

    def remove_item(
        self,
        url_key: str,
        order_item_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> Cart:
        """Remove an item from a cart

        Removes one item of the cart, whatever its quantity, with its add-ons. Works without a token for a guest cart; a member's cart only accepts that member's token. When you send a token and the cart is a guest cart, the cart (and the guest's other carts and orders) is attached to the signed-in member first.
        """
        response = self._caller.call(
            _op.Call(
                operation="removeCartItem",
                method="DELETE",
                path=f"/carts/{_op.segment(url_key)}/order_items/{_op.segment(order_item_id)}",
                auth="optional",
            ),
            options,
        )
        return _cast('Cart', _op.field(response, "cart"))

    def set_checkout_address(
        self,
        url_key: str,
        checkout_address_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> Cart:
        """Set the checkout address of a cart

        Uses one of the signed-in member's checkout addresses as both the billing and the shipping address of the cart and of every order in it still to be paid; a placed order keeps its address. `PATCH` on the same path does the same. Requires a token. When you send a token and the cart is a guest cart, the cart (and the guest's other carts and orders) is attached to the signed-in member first.
        """
        response = self._caller.call(
            _op.Call(
                operation="setCartCheckoutAddress",
                method="PUT",
                path=f"/carts/{_op.segment(url_key)}/checkout-addresses/{_op.segment(checkout_address_id)}",
                auth="required",
            ),
            options,
        )
        return _cast('Cart', _op.field(response, "cart"))

    def set_shipping_method(
        self,
        url_key: str,
        order_id: int,
        /,
        body: CartsSetShippingMethodBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> Cart:
        """Choose the shipping method of a cart's order

        Sets the shipping method of one order of the cart and updates its shipping price. The method must be one every listing of the order offers, online, with a rate for the order's logistic category when it has one; any other is refused with `422`. When a custom shipping amount was forced on the order, any shipping method is accepted and only its name changes; the forced amount stays. Works without a token. When you send a token and the cart is a guest cart, the cart (and the guest's other carts and orders) is attached to the signed-in member first.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateCartShippingMethod",
                method="PATCH",
                path=f"/carts/{_op.segment(url_key)}/orders/{_op.segment(order_id)}/shipping-method",
                auth="optional",
                body=body,
            ),
            options,
        )
        return _cast('Cart', _op.field(response, "cart"))

    def update_item(
        self,
        url_key: str,
        order_item_id: int,
        /,
        body: CartsUpdateItemBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> Cart:
        """Change the quantity of a cart item

        Sets the quantity of one item of the cart (it replaces the quantity, it does not add to it) and recomputes the item's amount from the price recorded when the item was added. When the listing's order type lets the buyer choose a quantity with the stock followed, the quantity must lie between the listing's minimum quantity and what is left in stock, as in the marketplace's own cart. Works without a token for a guest cart; a member's cart only accepts that member's token. When you send a token and the cart is a guest cart, the cart (and the guest's other carts and orders) is attached to the signed-in member first.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateCartItem",
                method="PUT",
                path=f"/carts/{_op.segment(url_key)}/order_items/{_op.segment(order_item_id)}",
                auth="optional",
                body=body,
            ),
            options,
        )
        return _cast('Cart', _op.field(response, "cart"))


class FrontCatalog:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def get(
        self,
        listing_id: int,
        /,
        *,
        locale: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> CatalogListing:
        """Get a listing of the catalogue

        Returns a listing the marketplace shows to everyone, with its images, attributes, variants, vendor and order type: what its page on the storefront shows. A listing that is not in the catalogue (a draft, one waiting for approval or refused, one of a vendor who is disabled, banned or hidden, one kept off the catalogue) is answered 404, as one that does not exist. Works without an access token; a token changes nothing.
        """
        response = self._caller.call(
            _op.Call(
                operation="getCatalogListing",
                method="GET",
                path=f"/catalog/listings/{_op.segment(listing_id)}",
                auth="optional",
                query={"locale": locale},
            ),
            options,
        )
        return _cast('CatalogListing', _op.field(response, "listing"))

    def search(
        self,
        *,
        q: str | None = None,
        category_id: int | None = None,
        seller_id: int | None = None,
        price_min: float | None = None,
        price_max: float | None = None,
        attributes: dict[str, object] | None = None,
        order_type: str | None = None,
        sort: str | None = None,
        locale: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> CatalogSearchResult:
        """Search the catalogue

        Returns the listings the marketplace shows to everyone, a page at a time, searched as on its storefront: the same criteria give the same listings, in the same order, with the same total as its search and category pages. The facets say what the listings found offer to filter on. Works without an access token; a token changes nothing.
        """
        response = self._caller.call(
            _op.Call(
                operation="searchCatalog",
                method="GET",
                path="/catalog/listings",
                auth="optional",
                query={
                    "q": q,
                    "category_id": category_id,
                    "seller_id": seller_id,
                    "price_min": price_min,
                    "price_max": price_max,
                    "attributes": attributes,
                    "order_type": order_type,
                    "sort": sort,
                    "locale": locale,
                    "page": page,
                    "limit": limit,
                },
            ),
            options,
        )
        return _cast('CatalogSearchResult', response)


class FrontCategories:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def get(
        self,
        category_id: int,
        /,
        *,
        locale: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> Category:
        """Get a category

        Returns one category with its descriptions and its whole tree of sub-categories. Works without an access token.
        """
        response = self._caller.call(
            _op.Call(
                operation="getCategory",
                method="GET",
                path=f"/categories/{_op.segment(category_id)}",
                auth="optional",
                query={"locale": locale},
            ),
            options,
        )
        return _cast('Category', _op.field(response, "category"))

    def list(
        self,
        *,
        locale: str | None = None,
        parent_id: int | None = None,
        is_featured: bool | None = None,
        child_count: int | None = None,
        product_count: int | None = None,
        limit: int | None = None,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[Category]:
        """List categories

        Returns the listing categories as a tree: top-level categories, each with its sub-categories nested in `children`. Filters apply to every category; a category whose parent is filtered out is returned at the top level. The list is not paginated. Works without an access token.
        """
        response = self._caller.call(
            _op.Call(
                operation="listCategories",
                method="GET",
                path="/categories",
                auth="optional",
                query={
                    "locale": locale,
                    "parent_id": parent_id,
                    "is_featured": is_featured,
                    "child_count": child_count,
                    "product_count": product_count,
                    "limit": limit,
                    "fields": fields,
                },
            ),
            options,
        )
        return _cast('_builtins.list[Category]', _op.field(response, "categories"))


class FrontCheckout:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def confirm(
        self,
        url_key: str,
        /,
        body: CheckoutConfirmBody | None = None,
        *,
        options: _op.RequestOptions | None = None,
    ) -> Checkout:
        """Pay a cart with the card collected by Stripe.js

        Holds each order's amount on the card, as the storefront does (one hold per seller's order), and places the orders whose hold succeeded. The amounts are read from the orders by the server. The answer is `placed` once every order is placed (the cart is then closed), or `requires_action` when the bank asks for 3-D Secure: run `stripe.handleNextAction({clientSecret})` for each of `payments`, then call this route again without `payment_method`. Calling it again is safe: an order already held is read again at Stripe, never held twice, and an order already placed stays as it is; on a closed cart, the answer is `placed`. After a refused card or an abandoned 3-D Secure, nothing is placed for that order and the cart stays open: send another `payment_method`.
        """
        response = self._caller.call(
            _op.Call(
                operation="confirmCartCheckout",
                method="POST",
                path=f"/carts/{_op.segment(url_key)}/checkout/confirm",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('Checkout', _op.field(response, "checkout"))

    def get(self, url_key: str, /, *, options: _op.RequestOptions | None = None) -> Checkout:
        """Read what a cart's payment needs

        Returns the amount to pay, read from the orders, the terms the buyer must accept, the Stripe publishable key, and what stops the payment (`blockers`), each with the order or line it is about. Nothing is changed. Requires the token of the member who owns the cart; a guest cart is attached to that member first.
        """
        response = self._caller.call(
            _op.Call(
                operation="getCartCheckout",
                method="GET",
                path=f"/carts/{_op.segment(url_key)}/checkout",
                auth="required",
            ),
            options,
        )
        return _cast('Checkout', _op.field(response, "checkout"))

    def start(
        self,
        url_key: str,
        /,
        body: CheckoutStartBody | None = None,
        *,
        options: _op.RequestOptions | None = None,
    ) -> Checkout:
        """Start paying a cart

        Runs the storefront's checks, records the buyer's acceptance of the terms and starts the payment. An order with nothing to pay is placed at once; when nothing is left to pay, the answer is `placed` and the cart is closed. Otherwise the answer is `requires_payment_method`, with a SetupIntent secret: collect the card with `stripe.confirmCardSetup()`, then send its `payment_method` to POST /carts/{url_key}/checkout/confirm. Calling it again starts again, with a new SetupIntent.
        """
        response = self._caller.call(
            _op.Call(
                operation="startCartCheckout",
                method="POST",
                path=f"/carts/{_op.segment(url_key)}/checkout",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('Checkout', _op.field(response, "checkout"))


class FrontCheckoutAddresses:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def create(
        self,
        body: CheckoutAddressesCreateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> CheckoutAddress:
        """Add an address

        Saves a new shipping address in the signed-in member's address book.
        """
        response = self._caller.call(
            _op.Call(
                operation="createCheckoutAddress",
                method="POST",
                path="/account/checkout-addresses",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('CheckoutAddress', _op.field(response, "checkout_address"))

    def delete(
        self,
        checkout_address_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> None:
        """Delete an address

        Removes one address from the signed-in member's address book.
        """
        self._caller.call(
            _op.Call(
                operation="deleteCheckoutAddress",
                method="DELETE",
                path=f"/account/checkout-addresses/{_op.segment(checkout_address_id)}",
                auth="required",
            ),
            options,
        )

    def get(
        self,
        checkout_address_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> CheckoutAddress:
        """Get an address

        Returns one address of the signed-in member's address book, as a bare object.
        """
        response = self._caller.call(
            _op.Call(
                operation="getCheckoutAddress",
                method="GET",
                path=f"/account/checkout-addresses/{_op.segment(checkout_address_id)}",
                auth="required",
            ),
            options,
        )
        return _cast('CheckoutAddress', _op.field(response, "checkout_address"))

    def list(self, *, options: _op.RequestOptions | None = None) -> _builtins.list[CheckoutAddress]:
        """List the signed-in member's addresses

        Returns every address saved in the signed-in member's address book, in `checkout_addresses` (empty when there is none).
        """
        response = self._caller.call(
            _op.Call(
                operation="listCheckoutAddresses",
                method="GET",
                path="/account/checkout-addresses",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[CheckoutAddress]', _op.field(response, "checkout_addresses"))

    def update(
        self,
        checkout_address_id: int,
        /,
        body: CheckoutAddressesUpdateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> CheckoutAddress:
        """Update an address

        Updates the fields you send on one of the signed-in member's addresses; fields you leave out keep their value. An empty value for `description`, `gender`, `first_name`, `last_name`, `address_line1`, `address_zipcode`, `address_city`, `address_country` or `mobile` also keeps the current value, whereas an empty `business_name`, `address_line2`, `address_state` or `phone` clears it.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateCheckoutAddress",
                method="PUT",
                path=f"/account/checkout-addresses/{_op.segment(checkout_address_id)}",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('CheckoutAddress', _op.field(response, "checkout_address"))


class FrontDirectories:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def get(
        self,
        user_key: str,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> DirectoriesGetResult:
        """Get a member's public profile

        Returns the public profile of a member: name, picture, member group and store presentation. Works without an access token.
        """
        response = self._caller.call(
            _op.Call(
                operation="getDirectoryUser",
                method="GET",
                path=f"/directories/{_op.segment(user_key)}",
                auth="optional",
            ),
            options,
        )
        return _cast('DirectoriesGetResult', _op.field(response, "user"))


class FrontListings:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def create(
        self,
        body: ListingsCreateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ListingsCreateResult:
        """Create a listing

        Creates a listing owned by the signed-in member. Any `user_id` you send is ignored. The listing gets the order type you name with `order_type_id` or `order_type_url_token`, or else the first one that the category and your group allow. One they do not allow is replaced by the only one they allow, or refused with status 422 when they allow several. Its currency and whether it requires shipping come from that order type. Unless you send `status`, it is published; its moderation status is `waiting` when the order type requires approval and `approved` otherwise. A listing refused is answered `422`, nothing saved, each field refused in `errors`: a missing title, a required attribute left empty, an attribute value refused by its attribute, an order type the listing's category or its seller's group does not allow (with the allowed ones in `order_types`). When the marketplace has reached the number of listings its offer includes, the listing is refused with status 403 (`listings_cap_reached`). When it has reached the number of sellers its offer includes, a member who has no listing yet is refused the same way (`sellers_cap_reached`). `can_create_listing` on `GET /auth/me` says so ahead.
        """
        response = self._caller.call(
            _op.Call(
                operation="createListing",
                method="POST",
                path="/listings",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('ListingsCreateResult', response)

    def get(self, listing_id: int, /, *, options: _op.RequestOptions | None = None) -> Listing:
        """Get one of your listings

        Returns a listing of the signed-in member, whatever its state, with what only its vendor sees (the attribute values kept for the vendor and the administrators). A listing of another member is answered 404, as one that does not exist: read it from the catalogue (`GET /catalog/listings/{listing_id}`).
        """
        response = self._caller.call(
            _op.Call(
                operation="getListing",
                method="GET",
                path=f"/listings/{_op.segment(listing_id)}",
                auth="required",
            ),
            options,
        )
        return _cast('Listing', _op.field(response, "listing"))

    def get_attachment(
        self,
        listing_id: int,
        attachment_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ListingAttachment:
        """Get a document of a listing

        Returns one document attached to a listing, in `attachment`. The same document is also in `attachement`, the misspelt key of the first versions, deprecated: it will be removed. Works without an access token for a listing of the catalogue (see `GET /catalog/listings/{listing_id}`); the signed-in member also reads those of their own listings.
        """
        response = self._caller.call(
            _op.Call(
                operation="getListingAttachment",
                method="GET",
                path=f"/listings/{_op.segment(listing_id)}/attachments/{_op.segment(attachment_id)}",
                auth="optional",
            ),
            options,
        )
        return _cast('ListingAttachment', _op.field(response, "attachment"))

    def list(
        self,
        *,
        page: int | None = None,
        limit: int | None = None,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Listing, Pagination]:
        """List your listings

        Returns the listings of the signed-in member, whatever their state (drafts, waiting for approval, refused, archived), newest first, 25 per page: what a vendor manages. To browse the listings the marketplace shows to everyone, search the catalogue (`GET /catalog/listings`).
        """
        response = self._caller.call(
            _op.Call(
                operation="listListings",
                method="GET",
                path="/listings",
                auth="required",
                query={"page": page, "limit": limit, "fields": fields},
            ),
            options,
        )
        return _cast('_op.Page[Listing, Pagination]', _op.page(response, "listings"))

    def iterate(
        self,
        *,
        limit: int | None = None,
        fields: str | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[Listing]:
        """Every item of listings.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                page=number,
                limit=100 if limit is None else limit,
                fields=fields,
                options=options,
            )
        )

    def list_assets(
        self,
        listing_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[ListingAsset]:
        """List the digital files of one of your listings

        Returns the downloadable files delivered to buyers of a listing of the signed-in member.
        """
        response = self._caller.call(
            _op.Call(
                operation="listListingAssets",
                method="GET",
                path=f"/listings/{_op.segment(listing_id)}/assets",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[ListingAsset]', _op.field(response, "assets"))

    def list_attachments(
        self,
        listing_id: int,
        /,
        *,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[ListingAttachment]:
        """List the documents of a listing

        Returns the documents attached to a listing, 25 per page. The response carries no paging information. Works without an access token for a listing of the catalogue (see `GET /catalog/listings/{listing_id}`); the signed-in member also reads those of their own listings.
        """
        response = self._caller.call(
            _op.Call(
                operation="listListingAttachments",
                method="GET",
                path=f"/listings/{_op.segment(listing_id)}/attachments",
                auth="optional",
                query={"page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_builtins.list[ListingAttachment]', _op.field(response, "attachments"))

    def list_attributes(
        self,
        *,
        tags: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[ListingAttribute, Pagination]:
        """List the listing attributes

        Returns the custom fields the marketplace defines for its listings, sorted by `sort_priority`, 75 per page, except those it keeps for its admins. Works without an access token; a token changes nothing.
        """
        response = self._caller.call(
            _op.Call(
                operation="listListingAttributes",
                method="GET",
                path="/listings/attributes",
                auth="optional",
                query={"tags": tags, "page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_op.Page[ListingAttribute, Pagination]', _op.page(response, "attributes"))

    def iterate_attributes(
        self,
        *,
        tags: str | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[ListingAttribute]:
        """Every item of listings.list_attributes(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list_attributes(
                tags=tags,
                page=number,
                limit=100 if limit is None else limit,
                options=options,
            )
        )

    def list_related(
        self,
        listing_id: int,
        /,
        *,
        type: Literal["up-sell", "cross-sell", "other"] | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[RelatedListing]:
        """List the relationships of a listing

        Returns the relationships from a parent listing, sorted by `sort_priority`. Only the relationships are returned, not the related listings themselves. Works without an access token for a listing of the catalogue (see `GET /catalog/listings/{listing_id}`); the signed-in member also reads those of their own listings.
        """
        response = self._caller.call(
            _op.Call(
                operation="listRelatedListings",
                method="GET",
                path=f"/listings/{_op.segment(listing_id)}/related",
                auth="optional",
                query={"type": type},
            ),
            options,
        )
        return _cast('_builtins.list[RelatedListing]', _op.field(response, "relationships"))

    def update(
        self,
        listing_id: int,
        /,
        body: ListingsUpdateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> ListingsUpdateResult:
        """Update one of your listings

        Updates a listing of the signed-in member. Only the fields you send change. `id` and `user_id` are ignored. Sending `attributes` changes the attributes sent and keeps the others: a required attribute already filled in need not be sent again. An update refused is answered `422`, nothing saved, each field refused in `errors`: a required attribute left empty, an attribute value refused by its attribute, a price under the minimum, an order type the listing's category or its seller's group does not allow (with the allowed ones in `order_types`).
        """
        response = self._caller.call(
            _op.Call(
                operation="updateListing",
                method="PATCH",
                path=f"/listings/{_op.segment(listing_id)}",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('ListingsUpdateResult', response)


class FrontOrders:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def add_attachment(
        self,
        order_id: int,
        /,
        body: OrdersAddAttachmentBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> OrderAttachment:
        """Attach a file to an order

        Attaches a file to an order. The signed-in member must be the customer or the vendor of the order. Send the file either as a public link in `url` (the file is downloaded and stored) or inline in `file` as a base64 data URI, not both. Accepted types: PDF, JPEG, PNG and GIF; any other answers `422`. The stored file gets a public link, returned in `url`.
        """
        response = self._caller.call(
            _op.Call(
                operation="addOrderAttachment",
                method="POST",
                path=f"/orders/{_op.segment(order_id)}/attachments",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('OrderAttachment', _op.field(response, "attachment"))

    def delete_attachment(
        self,
        order_id: int,
        attachment_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> None:
        """Delete an attachment of an order

        Deletes one file attached to an order. The signed-in member must be the customer or the vendor of the order; either of them can delete any attachment of the order.
        """
        self._caller.call(
            _op.Call(
                operation="deleteOrderAttachment",
                method="DELETE",
                path=f"/orders/{_op.segment(order_id)}/attachments/{_op.segment(attachment_id)}",
                auth="required",
            ),
            options,
        )

    def get(self, order_id: int, /, *, options: _op.RequestOptions | None = None) -> Order:
        """Get one of your orders

        Returns one order of the signed-in member, who must be its customer or its vendor.
        """
        response = self._caller.call(
            _op.Call(
                operation="getOrder",
                method="GET",
                path=f"/orders/{_op.segment(order_id)}",
                auth="required",
            ),
            options,
        )
        return _cast('Order', _op.field(response, "order"))

    def get_attachment(
        self,
        order_id: int,
        attachment_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> OrderAttachment:
        """Get an attachment of an order

        Returns one file attached to an order. The signed-in member must be the customer or the vendor of the order. The file is in `attachment`; it is also in `attachement`, the misspelt key of the first versions, deprecated: it will be removed.
        """
        response = self._caller.call(
            _op.Call(
                operation="getOrderAttachment",
                method="GET",
                path=f"/orders/{_op.segment(order_id)}/attachments/{_op.segment(attachment_id)}",
                auth="required",
            ),
            options,
        )
        return _cast('OrderAttachment', _op.field(response, "attachment"))

    def get_message(
        self,
        order_id: int,
        message_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> OrderMessage:
        """Get a message of an order

        Returns one message of the conversation of an order. The signed-in member must be the customer or the vendor of the order.
        """
        response = self._caller.call(
            _op.Call(
                operation="getOrderMessage",
                method="GET",
                path=f"/orders/{_op.segment(order_id)}/messages/{_op.segment(message_id)}",
                auth="required",
            ),
            options,
        )
        return _cast('OrderMessage', _op.field(response, "message"))

    def get_transaction(
        self,
        order_id: int,
        transaction_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> OrderTransaction:
        """Get a payment record of an order

        Returns one payment record of an order. The signed-in member must be the customer or the vendor of the order.
        """
        response = self._caller.call(
            _op.Call(
                operation="getOrderTransaction",
                method="GET",
                path=f"/orders/{_op.segment(order_id)}/transactions/{_op.segment(transaction_id)}",
                auth="required",
            ),
            options,
        )
        return _cast('OrderTransaction', _op.field(response, "transaction"))

    def list(
        self,
        *,
        id: str | None = None,
        status: str | None = None,
        order_number: str | None = None,
        cart_id: str | None = None,
        supplier_id: str | None = None,
        customer_id: str | None = None,
        start_on_date: str | None = None,
        fields: str | None = None,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[Order, Pagination]:
        """List your orders

        Returns the orders of the signed-in member: the orders they placed as a customer and the orders they received as a vendor, most recent checkout first. Draft orders are left out unless you ask for them with `status`; a vendor never gets the orders not placed yet (`draft`, `pending`), which are the buyer's cart and payment in progress. The filters combine with AND.
        """
        response = self._caller.call(
            _op.Call(
                operation="getOrders",
                method="GET",
                path="/orders",
                auth="required",
                query={
                    "id": id,
                    "status": status,
                    "order_number": order_number,
                    "cart_id": cart_id,
                    "supplier_id": supplier_id,
                    "customer_id": customer_id,
                    "start_on_date": start_on_date,
                    "fields": fields,
                    "page": page,
                    "limit": limit,
                },
            ),
            options,
        )
        return _cast('_op.Page[Order, Pagination]', _op.page(response, "orders"))

    def iterate(
        self,
        *,
        id: str | None = None,
        status: str | None = None,
        order_number: str | None = None,
        cart_id: str | None = None,
        supplier_id: str | None = None,
        customer_id: str | None = None,
        start_on_date: str | None = None,
        fields: str | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[Order]:
        """Every item of orders.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                id=id,
                status=status,
                order_number=order_number,
                cart_id=cart_id,
                supplier_id=supplier_id,
                customer_id=customer_id,
                start_on_date=start_on_date,
                fields=fields,
                page=number,
                limit=100 if limit is None else limit,
                options=options,
            )
        )

    def list_attachments(
        self,
        order_id: int,
        /,
        *,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[OrderAttachment]:
        """List the attachments of an order

        Returns the files attached to an order. The signed-in member must be the customer or the vendor of the order. Results are paged, 25 per page by default; the response carries no paging information.
        """
        response = self._caller.call(
            _op.Call(
                operation="listOrderAttachments",
                method="GET",
                path=f"/orders/{_op.segment(order_id)}/attachments",
                auth="required",
                query={"page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_builtins.list[OrderAttachment]', _op.field(response, "attachments"))

    def list_messages(
        self,
        order_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[OrderMessage]:
        """List the messages of an order

        Returns every message of the conversation of an order, in `messages` (empty when there is none). The signed-in member must be the customer or the vendor of the order.
        """
        response = self._caller.call(
            _op.Call(
                operation="listOrderMessages",
                method="GET",
                path=f"/orders/{_op.segment(order_id)}/messages",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[OrderMessage]', _op.field(response, "messages"))

    def list_transactions(
        self,
        order_id: int,
        /,
        *,
        options: _op.RequestOptions | None = None,
    ) -> _builtins.list[OrderTransaction]:
        """List the payment records of an order

        Returns the payment records of an order, in `transactions`. The signed-in member must be the customer or the vendor of the order. An order without any record answers an empty list.
        """
        response = self._caller.call(
            _op.Call(
                operation="listOrderTransactions",
                method="GET",
                path=f"/orders/{_op.segment(order_id)}/transactions",
                auth="required",
            ),
            options,
        )
        return _cast('_builtins.list[OrderTransaction]', _op.field(response, "transactions"))

    def send_message(
        self,
        order_id: int,
        /,
        body: OrdersSendMessageBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> OrderMessage:
        """Post a message on an order

        Adds a message to the conversation of an order, written by the signed-in member, who must be the customer or the vendor of the order. The author's `role` is set from the order: a member writes as the customer or as the vendor they are, never as the marketplace.
        """
        response = self._caller.call(
            _op.Call(
                operation="sendOrderMessage",
                method="POST",
                path=f"/orders/{_op.segment(order_id)}/messages",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('OrderMessage', _op.field(response, "message"))

    def update(
        self,
        order_id: int,
        /,
        body: OrdersUpdateBody,
        *,
        options: _op.RequestOptions | None = None,
    ) -> Order:
        """Update one of your orders

        Updates an order of the signed-in member, who must be its customer or its vendor. Send the fields to change, at the top level or wrapped in an `order` object. The customer may only set `status` to `customer_confirmed`. The vendor may set `status` to `accepted`, `declined`, `shipped`, `service_provided` or `canceled`, each from the statuses their order page allows it from, and change `fulfillment_status`, `tracking_number`, `shipping_carrier`, `refusal_reason`, `external_id`, `note`, `note_attributes`, `tags` and `meta_data`; on items, `status`, `refusal_reason` and `external_id`. No amount can be changed. Any other field or status answers `403`; an unknown status `422`. Each status has the effects it has on the order pages. Accepting (a new order, nothing else sent) captures the payment and tells the buyer; when the payment cannot be taken, nothing changes and the `422` says why in `reason`. Declining (a new order, `refusal_reason` required) and cancelling (an accepted order, `refusal_reason` optional) refund the buyer and tell them by e-mail; no other field may be sent with them. Shipping records the date and tells the buyer, with the `tracking_number` and `shipping_carrier` sent. The buyer confirming a shipped order tells the vendor. To accept some items of a new order and decline the others, send every item with its `status`, `accepted` or `declined`, a `refusal_reason` for each declined one, and the order `status` as `accepted` or not at all: the declined items are refunded, the rest captured, the buyer told. This needs Stripe Connect Standard and an order of several items (`403` `feature_unavailable` otherwise). An item's status cannot change once the order is answered. An item sent that is not one of the order's answers `422`, nothing saved.
        """
        response = self._caller.call(
            _op.Call(
                operation="updateOrder",
                method="PATCH",
                path=f"/orders/{_op.segment(order_id)}",
                auth="required",
                body=body,
            ),
            options,
        )
        return _cast('Order', _op.field(response, "order"))


class FrontReviews:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def list_for_user(
        self,
        user_key: str,
        /,
        *,
        as_: Literal["vendor", "customer"] | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> list[Review]:
        """List the reviews a member received

        Returns the public reviews about a member, newest first: by default the reviews the member received as a vendor, or with `as=customer` the reviews of the orders the member placed. Reviews written by the member are left out. Each party of a review comes as their public profile. The list is not paginated: `limit` caps its length. Works without an access token. An unknown member, or one hidden from visitors, has no reviews; so has a numeric `id`, which is not accepted.
        """
        response = self._caller.call(
            _op.Call(
                operation="listUserReviews",
                method="GET",
                path=f"/reviews/user/{_op.segment(user_key)}",
                auth="optional",
                query={"as": as_, "limit": limit},
            ),
            options,
        )
        return _cast('list[Review]', _op.field(response, "reviews"))


class FrontWishlist:
    def __init__(self, caller: _op.Caller) -> None:
        self._caller = caller

    def add(self, body: WishlistAddBody, *, options: _op.RequestOptions | None = None) -> None:
        """Add to the wishlist

        Saves a listing (by default) or a vendor (`type=vendor`) in the signed-in member's wishlist. An item already in the wishlist is a success too. An item that does not exist answers `404`.
        """
        self._caller.call(
            _op.Call(
                operation="addWishlistItem",
                method="POST",
                path="/wishlists",
                auth="required",
                body=body,
            ),
            options,
        )

    def has(
        self,
        item_id: int,
        /,
        *,
        type: Literal["listing", "vendor"] | None = None,
        options: _op.RequestOptions | None = None,
    ) -> bool:
        """Check whether an item is in the wishlist

        Tells whether a listing (by default) or a vendor (`type=vendor`) is in the signed-in member's wishlist. The answer is `{"exists": true}` or `false`.
        """
        response = self._caller.call(
            _op.Call(
                operation="checkWishlistItem",
                method="GET",
                path=f"/wishlists/{_op.segment(item_id)}/check",
                auth="required",
                query={"type": type},
            ),
            options,
        )
        return _cast('bool', _op.field(response, "exists"))

    def list(
        self,
        *,
        type: Literal["listing", "vendor"] | None = None,
        page: int | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _op.Page[WishlistItem, Pagination]:
        """List the signed-in member's wishlist

        Returns the listings (by default) or the vendors (`type=vendor`) saved in the signed-in member's wishlist, one page at a time. Listings that are no longer online and vendors that are no longer active are left out.
        """
        response = self._caller.call(
            _op.Call(
                operation="listWishlistItems",
                method="GET",
                path="/wishlists",
                auth="required",
                query={"type": type, "page": page, "limit": limit},
            ),
            options,
        )
        return _cast('_op.Page[WishlistItem, Pagination]', _op.page(response, "wishlists"))

    def iterate(
        self,
        *,
        type: Literal["listing", "vendor"] | None = None,
        limit: int | None = None,
        options: _op.RequestOptions | None = None,
    ) -> _Iterator[WishlistItem]:
        """Every item of wishlist.list(), page after page. 100 items a page unless `limit` says otherwise."""
        return _op.iterate(
            lambda number: self.list(
                type=type,
                page=number,
                limit=100 if limit is None else limit,
                options=options,
            )
        )

    def remove(
        self,
        item_id: int,
        /,
        *,
        type: Literal["listing", "vendor"] | None = None,
        options: _op.RequestOptions | None = None,
    ) -> None:
        """Remove from the wishlist

        Removes a listing (by default) or a vendor (`type=vendor`) from the signed-in member's wishlist. An item that is not in the wishlist answers `404`.
        """
        self._caller.call(
            _op.Call(
                operation="removeWishlistItem",
                method="DELETE",
                path=f"/wishlists/{_op.segment(item_id)}",
                auth="required",
                query={"type": type},
            ),
            options,
        )
