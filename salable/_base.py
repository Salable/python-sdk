"""What every API version's client shares. The clients are generated from versions.json."""

from __future__ import annotations

from importlib.metadata import PackageNotFoundError
from importlib.metadata import version as metadata_version
from types import TracebackType
from typing import Any, TypeVar
from urllib.parse import urlparse

import httpx
from kiota_abstractions.authentication.api_key_authentication_provider import (
    ApiKeyAuthenticationProvider,
    KeyLocation,
)
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import ParseNode, ParseNodeFactory, ParseNodeFactoryRegistry
from kiota_http.httpx_request_adapter import HttpxRequestAdapter
from kiota_http.kiota_client_factory import KiotaClientFactory
from kiota_http.middleware.options.retry_handler_option import RetryHandlerOption
from kiota_http.middleware.options.user_agent_handler_option import UserAgentHandlerOption
from kiota_serialization_json.json_parse_node_factory import JsonParseNodeFactory

DEFAULT_BASE_URL = "https://salable.app"
DEFAULT_TIMEOUT = 30.0
_PRODUCT_NAME = "salable-python"


def version() -> str:
    """Package version when installed, or 0.0.0 for a local checkout."""
    try:
        installed = metadata_version("salable-sdk")
    except PackageNotFoundError:
        return "0.0.0"
    if not installed or installed.startswith("dev-"):
        return "0.0.0"
    if installed.startswith("v"):
        return installed[1:]
    return installed


_Self = TypeVar("_Self", bound="SalableBase")


class _JsonFallbackParseNodeFactory(ParseNodeFactory):  # type: ignore[misc]
    """Reads a JSON body when a response is labeled text/plain.

    Kiota's text parser rejects objects, which surfaces as a parse error on
    create and update calls that return JSON with a text/plain content type.
    """

    def get_valid_content_type(self) -> str:
        raise RuntimeError("the factory supports multiple content types")

    def get_root_parse_node(self, content_type: str, content: bytes) -> ParseNode:
        media_type = content_type.split(";", 1)[0].strip().lower()
        if media_type == "text/plain":
            if _looks_like_json(content):
                return JsonParseNodeFactory().get_root_parse_node("application/json", content)
            snippet = content.strip().decode("utf-8", errors="replace")
            if len(snippet) > 200:
                snippet = snippet[:200]
            raise ValueError(f"salable: server returned text/plain instead of JSON: {snippet}")
        return ParseNodeFactoryRegistry().get_root_parse_node(content_type, content)


def _looks_like_json(content: bytes) -> bool:
    trimmed = content.lstrip()
    return bool(trimmed) and trimmed[:1] in {b"{", b"["}


def _validate_base_url(base_url: str) -> str:
    parsed = urlparse(base_url)
    if not parsed.hostname or parsed.scheme not in {"https", "http"}:
        raise ValueError(f'salable: invalid base URL "{base_url}"')
    return base_url.rstrip("/")


def _pin_version_header(client: httpx.AsyncClient, api_version: str) -> None:
    """Send ``version`` on every request from this client, including a caller-supplied one."""

    async def add_version(request: httpx.Request) -> None:
        request.headers["version"] = api_version

    client.event_hooks["request"].append(add_version)


def _allowed_hosts(base_url: str) -> list[str]:
    hosts = ["salable.app"]
    host = urlparse(base_url).hostname
    if host and host.lower() not in hosts:
        hosts.append(host.lower())
    return hosts


def _default_http_client(transport: httpx.AsyncBaseTransport | None) -> httpx.AsyncClient:
    user_agent = UserAgentHandlerOption()
    user_agent.product_name = _PRODUCT_NAME
    user_agent.product_version = version()

    options: dict[str, RequestOption] = {
        UserAgentHandlerOption.get_key(): user_agent,
        RetryHandlerOption.get_key(): RetryHandlerOption(delay=2, max_retries=3),
    }
    client_options: dict[str, Any] = {
        "timeout": httpx.Timeout(DEFAULT_TIMEOUT),
        "http2": transport is None,
    }
    if transport is not None:
        client_options["transport"] = transport
    client = httpx.AsyncClient(**client_options)
    return KiotaClientFactory.create_with_default_middleware(client, options)


class SalableBase:
    """Shared by every API version's client.

    The clients themselves are generated from versions.json: ``Salable`` for v1 and
    ``SalableV2``, ``SalableV3``, and so on for later versions. Each one carries its
    version's request builders and models on ``api`` and sends the same version on the
    ``version`` header of every request, so the two cannot disagree.

    Resource calls use the Kiota request builders on ``api``. Those methods are
    async and must be awaited. The default client calls ``https://salable.app``,
    times out after 30 seconds, retries 429, 503, and 504, and sends a
    ``salable-python/<version>`` User-Agent.

    A client passed as ``http_client`` replaces the default timeout, retries,
    and User-Agent. It still sends the version header. ``transport`` sits under
    that default middleware and is for tests. Do not pass both.
    """

    def __init__(
        self,
        api_key: str,
        api_version: str,
        *,
        base_url: str | None = None,
        http_client: httpx.AsyncClient | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        if api_key.strip() == "":
            raise ValueError("salable: api key is required")
        if http_client is not None and transport is not None:
            raise ValueError("salable: pass either an HTTP client or a transport, not both")
        if http_client is not None and not isinstance(http_client, httpx.AsyncClient):
            raise TypeError("salable: http client must be an httpx.AsyncClient")

        self.api_version = api_version
        origin = _validate_base_url(base_url if base_url is not None else DEFAULT_BASE_URL)
        self._http_client = (
            http_client if http_client is not None else _default_http_client(transport)
        )
        _pin_version_header(self._http_client, self.api_version)
        auth_provider = ApiKeyAuthenticationProvider(
            KeyLocation.Header,
            f"Bearer {api_key}",
            "Authorization",
            _allowed_hosts(origin),
        )
        adapter = HttpxRequestAdapter(
            auth_provider,
            _JsonFallbackParseNodeFactory(),
            http_client=self._http_client,
        )
        adapter.base_url = origin
        self._adapter = adapter

    @property
    def http_client(self) -> httpx.AsyncClient:
        """The ``httpx`` client used for every request."""
        return self._http_client

    async def aclose(self) -> None:
        """Close the underlying HTTP client."""
        await self._http_client.aclose()

    async def __aenter__(self: _Self) -> _Self:
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException] | None,
        exc: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        await self.aclose()
