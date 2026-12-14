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
    from ...models.error_response_body import ErrorResponseBody
    from ...models.get_currency_options_list_schema import GetCurrencyOptionsListSchema
    from .get_expand_query_parameter_type import GetExpandQueryParameterType
    from .item.currency_options_item_request_builder import CurrencyOptionsItemRequestBuilder

class CurrencyOptionsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/currency-options
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new CurrencyOptionsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/currency-options{?after*,before*,expand,limit*,price*,priceId*}", path_parameters)
    
    def by_id(self,id: str) -> CurrencyOptionsItemRequestBuilder:
        """
        Gets an item from the salable.sdk.api.currencyOptions.item collection
        param id: Resource ID
        Returns: CurrencyOptionsItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.currency_options_item_request_builder import CurrencyOptionsItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return CurrencyOptionsItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[CurrencyOptionsRequestBuilderGetQueryParameters]] = None) -> Optional[GetCurrencyOptionsListSchema]:
        """
        List Currency Options
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetCurrencyOptionsListSchema]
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
        from ...models.get_currency_options_list_schema import GetCurrencyOptionsListSchema

        return await self.request_adapter.send_async(request_info, GetCurrencyOptionsListSchema, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[CurrencyOptionsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        List Currency Options
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> CurrencyOptionsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: CurrencyOptionsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return CurrencyOptionsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class CurrencyOptionsRequestBuilderGetQueryParameters():
        """
        List Currency Options
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "price_id":
                return "priceId"
            if original_name == "after":
                return "after"
            if original_name == "before":
                return "before"
            if original_name == "expand":
                return "expand"
            if original_name == "limit":
                return "limit"
            if original_name == "price":
                return "price"
            return original_name
        
        after: Optional[str] = None

        before: Optional[str] = None

        expand: list[GetExpandQueryParameterType] = field(default_factory=list)

        # The number of records returned in a response. Value between 1 and 100. Defaults to 25.
        limit: Optional[int] = None

        # Returns only currency options linked to this price ID.
        price: Optional[str] = None

        # Deprecated: use `price` instead.
        price_id: Optional[str] = None

    
    @dataclass
    class CurrencyOptionsRequestBuilderGetRequestConfiguration(RequestConfiguration[CurrencyOptionsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

