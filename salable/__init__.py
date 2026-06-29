from kiota_abstractions.authentication.api_key_authentication_provider import (
    ApiKeyAuthenticationProvider,
    ApiKeyLocation,
)
from kiota_http.httpx_request_adapter import HttpxRequestAdapter

from .sdk.salable import create_salable


class Salable:
    def __init__(self, api_key: str) -> None:
        auth_provider = ApiKeyAuthenticationProvider(
            api_key=f"Bearer {api_key}",
            parameter_name="Authorization",
            key_location=ApiKeyLocation.header,
        )
        adapter = HttpxRequestAdapter(auth_provider)
        self.api = create_salable(adapter).api
