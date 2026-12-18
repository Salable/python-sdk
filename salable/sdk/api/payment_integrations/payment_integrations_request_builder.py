from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.base_request_builder import BaseRequestBuilder
from kiota_abstractions.base_request_configuration import RequestConfiguration
from kiota_abstractions.default_query_parameters import QueryParameters
from kiota_abstractions.get_path_parameters import get_path_parameters
from kiota_abstractions.method import Method
from kiota_abstractions.request_adapter import RequestAdapter
from kiota_abstractions.request_information import RequestInformation
from kiota_abstractions.request_option import RequestOption
from kiota_abstractions.serialization import Parsable, ParsableFactory
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from ...models.create_payment_integration_request_schema import CreatePaymentIntegrationRequestSchema
    from ...models.create_payment_integration_response_schema import CreatePaymentIntegrationResponseSchema
    from ...models.error_response_body import ErrorResponseBody
    from ...models.get_payment_integration_list_schema import GetPaymentIntegrationListSchema
    from .item.payment_integrations_item_request_builder import PaymentIntegrationsItemRequestBuilder

class PaymentIntegrationsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/payment-integrations
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new PaymentIntegrationsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/payment-integrations{?after*,before*,limit*}", path_parameters)
    
    def by_id(self,id: str) -> PaymentIntegrationsItemRequestBuilder:
        """
        Gets an item from the salable.sdk.api.paymentIntegrations.item collection
        param id: Resource ID
        Returns: PaymentIntegrationsItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.payment_integrations_item_request_builder import PaymentIntegrationsItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return PaymentIntegrationsItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[PaymentIntegrationsRequestBuilderGetQueryParameters]] = None) -> Optional[GetPaymentIntegrationListSchema]:
        """
        List Payment Integrations
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetPaymentIntegrationListSchema]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ...models.error_response_body import ErrorResponseBody

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorResponseBody,
            "401": ErrorResponseBody,
            "403": ErrorResponseBody,
            "404": ErrorResponseBody,
            "405": ErrorResponseBody,
            "429": ErrorResponseBody,
            "500": ErrorResponseBody,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.get_payment_integration_list_schema import GetPaymentIntegrationListSchema

        return await self.request_adapter.send_async(request_info, GetPaymentIntegrationListSchema, error_mapping)
    
    async def post(self,body: CreatePaymentIntegrationRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CreatePaymentIntegrationResponseSchema]:
        """
        Create a new Stripe standard account for the organisation
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CreatePaymentIntegrationResponseSchema]
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_post_request_information(
            body, request_configuration
        )
        from ...models.error_response_body import ErrorResponseBody

        error_mapping: dict[str, type[ParsableFactory]] = {
            "400": ErrorResponseBody,
            "401": ErrorResponseBody,
            "403": ErrorResponseBody,
            "404": ErrorResponseBody,
            "405": ErrorResponseBody,
            "429": ErrorResponseBody,
            "500": ErrorResponseBody,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.create_payment_integration_response_schema import CreatePaymentIntegrationResponseSchema

        return await self.request_adapter.send_async(request_info, CreatePaymentIntegrationResponseSchema, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[PaymentIntegrationsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        List Payment Integrations
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: CreatePaymentIntegrationRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Create a new Stripe standard account for the organisation
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.POST, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> PaymentIntegrationsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: PaymentIntegrationsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return PaymentIntegrationsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class PaymentIntegrationsRequestBuilderGetQueryParameters():
        """
        List Payment Integrations
        """
        after: Optional[str] = None

        before: Optional[str] = None

        # The number of records returned in a response. Value between 1 and 100. Defaults to 25.
        limit: Optional[int] = None

    
    @dataclass
    class PaymentIntegrationsRequestBuilderGetRequestConfiguration(RequestConfiguration[PaymentIntegrationsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class PaymentIntegrationsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

