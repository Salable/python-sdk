# Salable Python SDK

The official Python SDK for the [Salable](https://salable.app) API. It wraps the REST API for products, plans, subscriptions, and the rest of the Salable resources.

Package name: `salable-sdk`.

Requires **Python 3.10+**.

## Table of Contents

- [Getting Started](#getting-started)
  - [Installation](#installation)
  - [Initialisation](#initialisation)
  - [API versions](#api-versions)
  - [Options](#options)
- [CRUD Pattern](#crud-pattern)
- [Error Handling](#error-handling)
- [Query Parameters](#query-parameters)
- [Pagination](#pagination)
- [Contributing](#contributing)

## Getting Started

### Installation

```bash
pip install salable-sdk
```

Releases from the `beta` branch are prereleases. pip skips those unless you opt in:

```bash
pip install --pre salable-sdk
```

### Initialisation

Create one `Salable` client with your secret API key and reuse it. The default client calls `https://salable.app`, times out after 30 seconds, retries 429, 503, and 504, and sends a `salable-python/<version>` User-Agent.

```python
import asyncio

from salable import Salable

async def main() -> None:
    async with Salable("your-api-key") as salable:
        products = await salable.api.products.get()
        print(products)

asyncio.run(main())
```

Your API key is sent as a `Bearer` token on every request. Keep it out of source control.

### API versions

`Salable(...)` is the client for API `v1`, and it always will be. It never moves to a newer version, so upgrading the package does not change which API version your code calls.

Each later API version is a separate client created from `Salable`. When `v2` is published it will be `Salable.v2(...)`:

```python
v1 = Salable("your-api-key")
v2 = Salable.v2("your-api-key")
```

A client has its own version's request builders and models on `api`, and sends that version on the `version` header of every request. The header always matches the types, so you cannot call one version of the API with another version's methods. Both clients can run side by side, so you can migrate call by call.

`v1` models are in `salable.sdk.models`. Later versions get their own package, for example `salable.sdk.v2.models`.

`salable.API_VERSIONS` lists the versions in the package you have installed. A client reports its own on `api_version`.

When an API version is deprecated, creating its client raises a `DeprecationWarning` that names the replacement and the date the version stops working. A later major release removes it.

### Options

Pass `base_url` for another origin. Pass `http_client` for your own `httpx.AsyncClient`. A client passed as `http_client` replaces the default timeout, retries, and User-Agent, so set those on that client if you still want them. It still sends the version header. `aclose()` closes that client too.

```python
import httpx

from salable import Salable

salable = Salable(
    "your-api-key",
    base_url="https://salable.app",
    http_client=httpx.AsyncClient(timeout=10),
)
```

Close the client with `await salable.aclose()`, or use `async with`.

## CRUD Pattern

Every resource uses the same request-builder pattern. `await` the method each call returns.

| Operation | Method | Example |
|-----------|--------|---------|
| List all  | `.get()` | `await salable.api.products.get()` |
| Get one   | `.by_id(id).get()` | `await salable.api.products.by_id(id).get()` |
| Create    | `.post(body)` | `await salable.api.products.post(body)` |
| Update    | `.by_id(id).put(body)` | `await salable.api.products.by_id(id).put(body)` |
| Delete    | `.by_id(id).delete()` | `await salable.api.products.by_id(id).delete()` |

Product import is `salable.api.products.import_()`. `import` is a Python keyword, so the navigator keeps the trailing underscore. The HTTP path remains `/api/products/import`.

Create example:

```python
from salable.sdk.models.create_product_request_schema import CreateProductRequestSchema

product = await salable.api.products.post(
    CreateProductRequestSchema(name="My Product", is_active=True)
)
```

## Error Handling

Non-2xx responses raise `ErrorResponseBody`, which extends Kiota's `APIError`. `response_status_code` is the HTTP status.

```python
from salable import ErrorResponseBody

try:
    product = await salable.api.products.by_id("product-id").get()
except ErrorResponseBody as error:
    print(error.response_status_code, error.title)
```

| Status | Meaning |
|--------|---------|
| `400` | Bad request — check your request body |
| `401` | Unauthorised — check your API key |
| `403` | Forbidden — insufficient permissions |
| `404` | Resource not found |
| `429` | Rate limit exceeded. The default client retries this status. |
| `500` | Internal server error |

## Query Parameters

Query parameters use Kiota's `RequestConfiguration`. Types match the API: `limit` is a `str`, and `include_archived` is a `BooleanString` (`BooleanString.True_` or `BooleanString.False_`).

```python
from kiota_abstractions.base_request_configuration import RequestConfiguration

from salable.sdk.api.products.products_request_builder import ProductsRequestBuilder

query = ProductsRequestBuilder.ProductsRequestBuilderGetQueryParameters(
    limit="20",
    after="cursor-from-previous-page",
)
products = await salable.api.products.get(
    request_configuration=RequestConfiguration(query_parameters=query)
)
```

## Pagination

List responses include `next_cursor` and `previous_cursor`. Pass the previous page's `next_cursor` as `after` to read the next page. Pass `previous_cursor` as `before` to read the previous page.

```python
from kiota_abstractions.base_request_configuration import RequestConfiguration

from salable.sdk.api.products.products_request_builder import ProductsRequestBuilder

page = await salable.api.products.get()
if page is not None and page.next_cursor:
    query = ProductsRequestBuilder.ProductsRequestBuilderGetQueryParameters(
        after=page.next_cursor,
    )
    next_page = await salable.api.products.get(
        request_configuration=RequestConfiguration(query_parameters=query)
    )
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for how the client is generated and how API versions are added, deprecated, and removed.
