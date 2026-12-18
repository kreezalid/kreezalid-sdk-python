<img src="https://raw.githubusercontent.com/kreezalid/kreezalid-sdk-python/main/.github/kreezalid-logo.png" alt="Kreezalid" width="340">

# Kreezalid SDK for Python

Python client for the Kreezalid Front, Admin and Partners APIs, for developers who export data, sync a catalog or automate a Kreezalid marketplace. Runs on Python 3.10 or later, synchronous, built on `httpx`.

## Install

```sh
pip install kreezalid
```

## First call

Export the accepted orders of a marketplace through the Admin API:

```python
import os

from kreezalid import Kreezalid

with Kreezalid(
    "https://goodkarma.mykreezalid.com",
    admin_key=os.environ["KREEZALID_ADMIN_KEY"],
    admin_secret=os.environ["KREEZALID_ADMIN_SECRET"],
) as kreezalid:
    for order in kreezalid.admin.orders.iterate(status="accepted"):
        print(order["order_number"], order["status"], order["amount"], order["currency"])
# 24066NK41YSO accepted 55.00 EUR
# 2406AVHQD88B accepted 55.00 EUR
```

`iterate()` reads every page, 100 orders at a time, and hands over each order once.

## The three APIs

One client, one namespace per API. The client keeps one connection pool for the three: create it once and reuse it, or use it in a `with` block to close the pool at the end.

| Namespace | Acts as | Credentials |
|-----------|---------|-------------|
| `front` | A member of the marketplace, buyer or seller | Email and password, exchanged for an access token |
| `admin` | The marketplace | An administrator's API key and secret: `admin_key`, `admin_secret` |
| `partners` | One seller, to connect an ERP or a PIM | The API key and secret of the seller's account: `partner_key`, `partner_secret` |

```python
kreezalid = Kreezalid(
    "https://goodkarma.mykreezalid.com",
    partner_key=os.environ["KREEZALID_SELLER_KEY"],
    partner_secret=os.environ["KREEZALID_SELLER_SECRET"],
)

listing = kreezalid.partners.listings.get(4242)
```

`FrontClient`, `AdminClient` and `PartnersClient` work alone too, with the same options. A marketplace with its own domain is called on that domain.

## Models

Responses are the JSON the API sends, decoded, and typed with `TypedDict`s: `order["status"]` is checked by mypy or Pyright and completed by your editor, and nothing is converted on the way. A field the API leaves out is simply absent: read optional fields with `.get()`.

Each API describes its resources in its own way, so a model belongs to its API: `kreezalid.front.Listing`, `kreezalid.admin.Listing` and `kreezalid.partners.Listing` are three types, as are `Order`, `User` and the variants: `kreezalid.front.ListingVariant`, `kreezalid.admin.Variant` and `kreezalid.partners.Variant`. Models the APIs write identically, such as `Pagination`, are shared.

```python
from kreezalid.admin import Order
```

Amounts come as strings, as the API sends them (`"55.00"`): convert them with `Decimal` where you calculate.

Arguments follow the API: path parameters are positional (`orders.get(12)`), query parameters are keywords (`orders.list(status="accepted", limit=50)`), and a request body is one dict, sent as it is. A key left out of it is not sent; a key set to `None` sends `null`.

## Front API sessions

```python
kreezalid.front.auth.login({"email": "claire.martin@example.com", "password": os.environ["KREEZALID_MEMBER_PASSWORD"]})
me = kreezalid.front.auth.me()
print(me["user"]["email"])
```

A sign-in gives an access token, valid for one hour, and a refresh token. The client keeps both in memory. When the API refuses the access token, the client renews it with the refresh token, once, and sends the call again; threads refused together share one renewal. When the refresh token is refused too, the call raises `AuthenticationError`, the tokens are cleared and `on_session_expired` runs.

To keep the tokens elsewhere, such as a session of your web framework, pass `token_store`, any object with `get()`, `set(value)` and `clear()`. It stores one string, the same one the TypeScript SDK writes.

A storefront rendered on a server passes `storefront_key`, `server_secret` and `visitor_ip`: rate limits and failed sign-ins are then counted per visitor. Take the visitor's address from your hosting platform, not from a header the visitor writes.

## Pagination

`list()` reads one page. `iterate()` reads them all, one request per page as you go, and hands over each item once:

```python
page = kreezalid.admin.listings.list(limit=50)
print(len(page.data), page.has_more)

for listing in kreezalid.admin.listings.iterate():
    print(listing["id"], listing["title"])
```

## Errors

A call the API refuses raises a subclass of `kreezalid.KreezalidError`, with `status`, a stable `code` to test in your code, and a `message` written for a person.

| Class | Status | Extra |
|-------|--------|-------|
| `ValidationError` | 422 | `fields`: the message of each refused field; `errors`: each field with its code |
| `AuthenticationError` | 401 | — |
| `ForbiddenError` | 403 | — |
| `NotFoundError` | 404 | — |
| `RateLimitError` | 429 | `retry_after`, in seconds |
| `ApiError` | other | — |
| `NetworkError` | 0 | No response: network error or timeout (30 seconds by default, `timeout=`). |

A 429 or a 503 is tried again twice, after the `Retry-After` the API sends, up to 60 seconds; a longer wait raises at once. Other requests are never sent twice, so a failed `POST` does not create two orders.

Some writes of the Admin and Partners APIs answer `200` with `{"success": false, "message": "..."}` when they refuse a change. The SDK returns that body as it is, without raising: read `success` after those calls.

## Endpoints not wrapped yet

```python
categories = kreezalid.front.request("GET", "/categories", query={"locale": "fr"})
```

## How the SDK follows the API

The models and operations are generated from the OpenAPI specifications of the three APIs. Authentication, retries, pagination and errors are written by hand. A new version is released after each platform release that changes an API, never before, so a version does not call an operation the API does not have yet.

Before 1.0.0, an added operation, field or model is a patch version, which `kreezalid~=0.1.0` installs. A change that breaks existing code is a minor version, chosen by the team, and the [CHANGELOG](https://github.com/kreezalid/kreezalid-sdk-python/blob/main/CHANGELOG.md) says what to change in your code. From 1.0.0 on, additions are minor versions and breaking changes major ones.

## Documentation

- [Front API](https://developers.kreezalid.com/apis/front-api/), [Admin API](https://developers.kreezalid.com/apis/admin-api/), [Partners API](https://developers.kreezalid.com/apis/partners-api/)

## Contributing

Issues and pull requests are welcome. The SDK is generated in Kreezalid's main repository and mirrored here: a fix to a generated file goes into the generator, and the team carries a merged pull request over, with you as its author.

## License

MIT. See [LICENSE](https://github.com/kreezalid/kreezalid-sdk-python/blob/main/LICENSE).
