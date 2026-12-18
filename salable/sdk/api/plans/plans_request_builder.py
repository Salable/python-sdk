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
    from ...models.create_plan_request_schema import CreatePlanRequestSchema
    from ...models.create_plan_response_schema import CreatePlanResponseSchema
    from ...models.error_response_body import ErrorResponseBody
    from ...models.get_plan_list_schema import GetPlanListSchema
    from .get_currency_query_parameter_type import GetCurrencyQueryParameterType
    from .get_expand_query_parameter_type import GetExpandQueryParameterType
    from .get_include_filter_options_query_parameter_type import GetIncludeFilterOptionsQueryParameterType
    from .get_interval_query_parameter_type import GetIntervalQueryParameterType
    from .item.plans_item_request_builder import PlansItemRequestBuilder
    from .save.save_request_builder import SaveRequestBuilder

class PlansRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/plans
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new PlansRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/plans{?after*,before*,currency*,expand,includeArchived*,includeFilterOptions*,interval*,intervalCount*,isActive*,limit*,product,productId,search*,sort*}", path_parameters)
    
    def by_id(self,id: str) -> PlansItemRequestBuilder:
        """
        Gets an item from the salable.sdk.api.plans.item collection
        param id: Resource ID
        Returns: PlansItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.plans_item_request_builder import PlansItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return PlansItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[PlansRequestBuilderGetQueryParameters]] = None) -> Optional[GetPlanListSchema]:
        """
        List Plans
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetPlanListSchema]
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
        from ...models.get_plan_list_schema import GetPlanListSchema

        return await self.request_adapter.send_async(request_info, GetPlanListSchema, error_mapping)
    
    async def post(self,body: CreatePlanRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CreatePlanResponseSchema]:
        """
        Create Plan
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CreatePlanResponseSchema]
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
        from ...models.create_plan_response_schema import CreatePlanResponseSchema

        return await self.request_adapter.send_async(request_info, CreatePlanResponseSchema, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[PlansRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        List Plans
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: CreatePlanRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Create Plan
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
    
    def with_url(self,raw_url: str) -> PlansRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: PlansRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return PlansRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def save(self) -> SaveRequestBuilder:
        """
        The save property
        """
        from .save.save_request_builder import SaveRequestBuilder

        return SaveRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class PlansRequestBuilderGetQueryParameters():
        """
        List Plans
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "include_archived":
                return "includeArchived"
            if original_name == "include_filter_options":
                return "includeFilterOptions"
            if original_name == "interval_count":
                return "intervalCount"
            if original_name == "is_active":
                return "isActive"
            if original_name == "product_id":
                return "productId"
            if original_name == "after":
                return "after"
            if original_name == "before":
                return "before"
            if original_name == "currency":
                return "currency"
            if original_name == "expand":
                return "expand"
            if original_name == "interval":
                return "interval"
            if original_name == "limit":
                return "limit"
            if original_name == "product":
                return "product"
            if original_name == "search":
                return "search"
            if original_name == "sort":
                return "sort"
            return original_name
        
        after: Optional[str] = None

        before: Optional[str] = None

        currency: Optional[GetCurrencyQueryParameterType] = None

        expand: list[GetExpandQueryParameterType] = field(default_factory=list)

        include_archived: Optional[bool] = None

        include_filter_options: Optional[GetIncludeFilterOptionsQueryParameterType] = None

        interval: Optional[GetIntervalQueryParameterType] = None

        interval_count: Optional[str] = None

        is_active: Optional[str] = None

        # The number of records returned in a response. Value between 1 and 100. Defaults to 25.
        limit: Optional[int] = None

        # Accepts a comma-separated list of product IDs. Returns plans belonging to any of the specified product IDs.
        product: Optional[list[str]] = None

        # Deprecated: use `product` instead.
        product_id: Optional[list[str]] = None

        search: Optional[str] = None

        # Sort results by a field and direction. Supported values: id:asc, id:desc, name:asc, name:desc, product:asc, product:desc, status:asc, status:desc, createdAt:asc, createdAt:desc, updatedAt:asc, updatedAt:desc.
        sort: Optional[str] = None

    
    @dataclass
    class PlansRequestBuilderGetRequestConfiguration(RequestConfiguration[PlansRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class PlansRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

