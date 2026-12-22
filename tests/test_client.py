"""Unit tests for the Salable client wrapper."""

from __future__ import annotations

import json
from collections.abc import Callable
from importlib.metadata import PackageNotFoundError

import httpx
import pytest
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.method import Method
from kiota_abstractions.request_information import RequestInformation
from kiota_http.middleware.retry_handler import RetryHandler
from kiota_http.middleware.user_agent_handler import UserAgentHandler

import salable
from salable import (
    API_VERSIONS,
    DEFAULT_TIMEOUT,
    ErrorResponseBody,
    Salable,
    SalableBase,
    version,
)
from salable.sdk.api.products.products_request_builder import ProductsRequestBuilder
from salable.sdk.models.create_product_request_schema import CreateProductRequestSchema

# The hand-written tests use the plain client, which is API v1. test_every_built_version
# covers the other versions in versions.json without naming any.
API_VERSION = "v1"


@pytest.fixture
async def open_client() -> Callable[..., Salable]:
    clients: list[Salable] = []

    def make(*args: object, **kwargs: object) -> Salable:
        client = Salable(*args, **kwargs)  # type: ignore[arg-type]
        clients.append(client)
        return client

    yield make
    for client in clients:
        await client.aclose()


def test_rejects_empty_api_key() -> None:
    for api_key in ("", "   "):
        with pytest.raises(ValueError, match="api key is required"):
            Salable(api_key)


def test_rejects_version_argument() -> None:
    with pytest.raises(TypeError):
        Salable("key", version="v2")  # type: ignore[call-arg]


async def test_client_sends_its_version(open_client: Callable[..., Salable]) -> None:
    seen: dict[str, str] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["version"] = request.headers.get("version", "")
        seen["auth"] = request.headers.get("Authorization", "")
        return httpx.Response(
            200,
            headers={"Content-Type": "application/json"},
            json={"data": [], "hasMore": False},
        )

    client = open_client("secret-key", transport=httpx.MockTransport(handler))
    await client.api.products.get()

    assert client.api_version == API_VERSION
    assert seen["version"] == API_VERSION
    assert seen["auth"] == "Bearer secret-key"


async def test_custom_http_client_sends_version_header() -> None:
    seen: dict[str, str] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["version"] = request.headers.get("version", "")
        seen["auth"] = request.headers.get("Authorization", "")
        return httpx.Response(
            200,
            headers={"Content-Type": "application/json"},
            json={"data": [], "hasMore": False},
        )

    custom = httpx.AsyncClient(transport=httpx.MockTransport(handler))
    client = Salable("secret-key", http_client=custom)
    try:
        await client.api.products.get()
    finally:
        await client.aclose()

    assert seen["version"] == API_VERSION
    assert seen["auth"] == "Bearer secret-key"


@pytest.mark.filterwarnings("ignore:Salable API:DeprecationWarning")
async def test_every_built_version_has_an_entry_point_and_sends_its_own_header() -> None:
    """Covers every version in versions.json without naming one."""
    assert API_VERSIONS
    clients = [
        value
        for value in vars(salable).values()
        if isinstance(value, type) and issubclass(value, SalableBase) and value is not SalableBase
    ]
    assert len(clients) == len(API_VERSIONS)

    for api_version in API_VERSIONS:
        seen: dict[str, str] = {}

        def handler(request: httpx.Request, seen: dict[str, str] = seen) -> httpx.Response:
            seen["version"] = request.headers.get("version", "")
            return httpx.Response(200, headers={"Content-Type": "application/json"}, json={})

        # v1 is the plain client. Every later version is a factory on it.
        create = Salable if api_version == "v1" else getattr(Salable, api_version)
        client = create("secret-key", transport=httpx.MockTransport(handler))
        try:
            package = "salable.sdk" if api_version == "v1" else f"salable.sdk.{api_version}"
            assert type(client) in clients
            assert type(client.api).__module__ == f"{package}.api.api_request_builder"
            await client.http_client.get("https://salable.app/api/products")
        finally:
            await client.aclose()

        assert client.api_version == api_version
        assert seen["version"] == api_version


def test_rejects_invalid_base_url() -> None:
    for base_url in ("not a url", "ftp://example.com"):
        with pytest.raises(ValueError, match="invalid base URL"):
            Salable("key", base_url=base_url)


async def test_rejects_transport_and_http_client_together() -> None:
    custom = httpx.AsyncClient()
    try:
        with pytest.raises(ValueError, match="not both"):
            Salable(
                "key",
                http_client=custom,
                transport=httpx.MockTransport(lambda request: httpx.Response(200)),
            )
    finally:
        await custom.aclose()


async def test_default_client_has_timeout(open_client: Callable[..., Salable]) -> None:
    client = open_client("key")
    assert client.http_client.timeout == httpx.Timeout(DEFAULT_TIMEOUT)


async def test_custom_http_client_replaces_default_stack(
    open_client: Callable[..., Salable],
) -> None:
    custom = httpx.AsyncClient(timeout=5)
    client = open_client("key", http_client=custom)
    assert client.http_client is custom


def test_version_falls_back_for_local_checkout(monkeypatch: pytest.MonkeyPatch) -> None:
    def missing(name: str) -> str:
        raise PackageNotFoundError

    monkeypatch.setattr("salable._base.metadata_version", missing)
    assert version() == "0.0.0"

    monkeypatch.setattr("salable._base.metadata_version", lambda name: "dev-local")
    assert version() == "0.0.0"

    monkeypatch.setattr("salable._base.metadata_version", lambda name: "v1.2.3")
    assert version() == "1.2.3"


async def test_default_client_retries_gateway_and_rate_limit(
    open_client: Callable[..., Salable],
) -> None:
    client = open_client("key")
    retry = _handler(client, RetryHandler)
    user_agent = _handler(client, UserAgentHandler)
    assert retry.retry_on_status_codes == {429, 503, 504}
    assert retry.options.max_retry == 3
    assert user_agent.options.product_name == "salable-python"
    assert user_agent.options.product_version == version()


async def test_products_list_sends_bearer_token_user_agent_and_query(
    open_client: Callable[..., Salable],
) -> None:
    seen: dict[str, str] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["auth"] = request.headers.get("Authorization", "")
        seen["user_agent"] = request.headers.get("User-Agent", "")
        seen["url"] = str(request.url)
        return httpx.Response(
            200,
            headers={"Content-Type": "application/json"},
            json={
                "data": [],
                "hasMore": False,
                "nextCursor": "cursor-1",
                "previousCursor": None,
            },
        )

    client = open_client("secret-key", transport=httpx.MockTransport(handler))
    query = ProductsRequestBuilder.ProductsRequestBuilderGetQueryParameters(
        limit="20",
        after="cursor-from-previous-page",
    )
    products = await client.api.products.get(
        request_configuration=RequestConfiguration(query_parameters=query)
    )

    assert products is not None
    assert products.next_cursor == "cursor-1"
    assert seen["auth"] == "Bearer secret-key"
    assert "salable-python/" in seen["user_agent"]
    assert seen["url"].split("?", 1)[0] == "https://salable.app/api/products"
    assert "limit=20" in seen["url"]
    assert "after=cursor-from-previous-page" in seen["url"]


async def test_custom_base_url_receives_bearer_token(
    open_client: Callable[..., Salable],
) -> None:
    seen: dict[str, str] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["auth"] = request.headers.get("Authorization", "")
        seen["url"] = str(request.url)
        return httpx.Response(
            200,
            headers={"Content-Type": "application/json"},
            json={"data": [], "hasMore": False},
        )

    client = open_client(
        "secret-key",
        base_url="https://staging.example.com/",
        transport=httpx.MockTransport(handler),
    )
    await client.api.products.get()

    assert seen["auth"] == "Bearer secret-key"
    assert seen["url"].split("?", 1)[0] == "https://staging.example.com/api/products"


async def test_disallowed_host_is_not_authenticated(
    open_client: Callable[..., Salable],
) -> None:
    client = open_client("secret-key", base_url="https://staging.example.com")
    provider = client._adapter._authentication_provider  # noqa: SLF001

    denied = RequestInformation(Method.GET, "https://evil.example/api", {})
    # Kiota 1.18 leaves the request unauthenticated. Earlier releases raise.
    try:
        await provider.authenticate_request(denied)
    except ValueError:
        pass
    assert denied.headers.get("Authorization") == set()

    allowed = RequestInformation(Method.GET, "https://salable.app/api/products", {})
    await provider.authenticate_request(allowed)
    assert allowed.headers.get("Authorization") == {"Bearer secret-key"}


async def test_products_create_sends_json_body(open_client: Callable[..., Salable]) -> None:
    seen: dict[str, str] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["content_type"] = request.headers.get("Content-Type", "")
        seen["content_encoding"] = request.headers.get("Content-Encoding", "")
        seen["body"] = request.content.decode()
        return httpx.Response(
            201,
            headers={"Content-Type": "application/json"},
            json={"data": {"id": "prod_123", "name": "Demo Product", "isActive": True}},
        )

    client = open_client("secret-key", transport=httpx.MockTransport(handler))
    created = await client.api.products.post(
        CreateProductRequestSchema(name="Demo Product", is_active=True)
    )

    assert created is not None
    assert created.data is not None
    assert created.data.id == "prod_123"
    assert seen["content_type"].startswith("application/json")
    assert seen["content_encoding"] == ""
    assert json.loads(seen["body"])["name"] == "Demo Product"
    assert json.loads(seen["body"])["isActive"] is True


async def test_products_create_reads_json_labeled_text_plain(
    open_client: Callable[..., Salable],
) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            201,
            headers={"Content-Type": "text/plain; charset=utf-8"},
            content=b'{"data":{"id":"prod_text","name":"Demo Product","isActive":true}}',
        )

    client = open_client("secret-key", transport=httpx.MockTransport(handler))
    created = await client.api.products.post(
        CreateProductRequestSchema(name="Demo Product", is_active=True)
    )

    assert created is not None
    assert created.data is not None
    assert created.data.id == "prod_text"


async def test_api_error_is_error_response_body(open_client: Callable[..., Salable]) -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(
            404,
            headers={"Content-Type": "application/json"},
            json={"title": "Not found", "detail": "missing product"},
        )

    client = open_client("secret-key", transport=httpx.MockTransport(handler))
    with pytest.raises(ErrorResponseBody) as caught:
        await client.api.products.by_id("missing").get()

    error = caught.value
    assert error.response_status_code == 404
    assert error.title == "Not found"
    assert error.detail == "missing product"


def _handler(
    client: Salable, kind: type[RetryHandler] | type[UserAgentHandler]
) -> RetryHandler | UserAgentHandler:
    current = client.http_client._transport.pipeline._first_middleware  # noqa: SLF001
    while current is not None:
        if isinstance(current, kind):
            return current
        current = current.next
    raise AssertionError(f"{kind.__name__} missing")
