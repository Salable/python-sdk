# Salable Python SDK

The official Python SDK for the [Salable](https://salable.app) API. An easy, type-safe wrapper that makes it simple to manage products, plans, subscriptions, and more.

## Table of Contents

- [Getting Started](#getting-started)
  - [Installation](#installation)
  - [Initialisation](#initialisation)
- [CRUD Pattern](#crud-pattern)
- [Error Handling](#error-handling)
- [Query Parameters](#query-parameters)

---

## Getting Started

### Installation

```bash
pip install salable-sdk
```

### Initialisation

Create a single `Salable` instance using your secret API key. All API calls are made through this instance.

```python
from salable import Salable

salable = Salable('your-api-key')
```

> Your API key is sent as a `Bearer` token on every request. Keep it secure and out of version control.

---

## CRUD Pattern

Every resource follows the same fluent interface pattern:

| Operation | Method | Example |
|-----------|--------|---------|
| List all  | `.get()` | `salable.api.products.get()` |
| Get one   | `.by_id(id).get()` | `salable.api.products.by_id(id).get()` |
| Create    | `.post(body)` | `salable.api.products.post({ 'name': '...' })` |
| Update    | `.by_id(id).put(body)` | `salable.api.products.by_id(id).put({ 'name': '...' })` |
| Delete    | `.by_id(id).delete()` | `salable.api.products.by_id(id).delete()` |

---

## Error Handling

All methods raise an `ErrorResponseBody` for non-2xx responses. Wrap calls in a `try/except` block:

```python
try:
    product = await salable.api.products.by_id('product-id').get()
    print(product)
except Exception as error:
    print('API error:', error)
```

Common HTTP status codes returned:

| Status | Meaning |
|--------|---------|
| `400` | Bad request — check your request body |
| `401` | Unauthorised — check your API key |
| `403` | Forbidden — insufficient permissions |
| `404` | Resource not found |
| `429` | Rate limit exceeded |
| `500` | Internal server error |

---

## Query Parameters

Query parameters are passed via the optional `request_configuration` argument accepted by every `.get()` call:

```python
await salable.api.products.get(
    request_configuration={
        'queryParameters': {
            'limit': '20',
            'after': 'cursor-from-previous-page',
            'before': 'cursor-for-previous-page',
            'search': 'keyword',
        }
    }
)
```

Pagination uses cursor-based `after` / `before` values returned in list responses.
