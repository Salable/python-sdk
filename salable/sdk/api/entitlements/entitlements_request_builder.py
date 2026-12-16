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
    from ...models.create_entitlement_request_schema import CreateEntitlementRequestSchema
    from ...models.create_entitlement_response_schema import CreateEntitlementResponseSchema
    from ...models.error_response_body import ErrorResponseBody
    from ...models.get_entitlements_list_schema import GetEntitlementsListSchema
    from .check.check_request_builder import CheckRequestBuilder
    from .item.entitlements_item_request_builder import EntitlementsItemRequestBuilder

class EntitlementsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/entitlements
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new EntitlementsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/entitlements{?after*,before*,limit*,plan*,planId*,search*,sort*}", path_parameters)
    
    def by_id(self,id: str) -> EntitlementsItemRequestBuilder:
        """
        Gets an item from the salable.sdk.api.entitlements.item collection
        param id: Resource ID
        Returns: EntitlementsItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.entitlements_item_request_builder import EntitlementsItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return EntitlementsItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[EntitlementsRequestBuilderGetQueryParameters]] = None) -> Optional[GetEntitlementsListSchema]:
        """
        List Entitlements
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetEntitlementsListSchema]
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
        from ...models.get_entitlements_list_schema import GetEntitlementsListSchema

        return await self.request_adapter.send_async(request_info, GetEntitlementsListSchema, error_mapping)
    
    async def post(self,body: CreateEntitlementRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CreateEntitlementResponseSchema]:
        """
        Create Entitlement
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CreateEntitlementResponseSchema]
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
        from ...models.create_entitlement_response_schema import CreateEntitlementResponseSchema

        return await self.request_adapter.send_async(request_info, CreateEntitlementResponseSchema, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[EntitlementsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        List Entitlements
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: CreateEntitlementRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Create Entitlement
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
    
    def with_url(self,raw_url: str) -> EntitlementsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: EntitlementsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return EntitlementsRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def check(self) -> CheckRequestBuilder:
        """
        The check property
        """
        from .check.check_request_builder import CheckRequestBuilder

        return CheckRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class EntitlementsRequestBuilderGetQueryParameters():
        """
        List Entitlements
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "plan_id":
                return "planId"
            if original_name == "after":
                return "after"
            if original_name == "before":
                return "before"
            if original_name == "limit":
                return "limit"
            if original_name == "plan":
                return "plan"
            if original_name == "search":
                return "search"
            if original_name == "sort":
                return "sort"
            return original_name
        
        after: Optional[str] = None

        before: Optional[str] = None

        # The number of records returned in a response. Value between 1 and 100. Defaults to 25.
        limit: Optional[int] = None

        # Returns only entitlements linked to this plan ID.
        plan: Optional[str] = None

        # Deprecated: use `plan` instead.
        plan_id: Optional[str] = None

        search: Optional[str] = None

        # Sort results by a field and direction. Supported values: name:asc, name:desc, createdAt:asc, createdAt:desc, updatedAt:asc, updatedAt:desc.
        sort: Optional[str] = None

    
    @dataclass
    class EntitlementsRequestBuilderGetRequestConfiguration(RequestConfiguration[EntitlementsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class EntitlementsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

