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
    from ...models.get_usage_list_schema import GetUsageListSchema
    from .get_sort_query_parameter_type import GetSortQueryParameterType
    from .get_status_query_parameter_type import GetStatusQueryParameterType

class UsageRecordsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/usage-records
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new UsageRecordsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/usage-records?meterSlug={meterSlug}&owner={owner}&status={status}{&after*,before*,limit*,sort*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[UsageRecordsRequestBuilderGetQueryParameters]] = None) -> Optional[GetUsageListSchema]:
        """
        Response is sorted by createdAt in ascending order. The pagination is cursor based.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetUsageListSchema]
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
        from ...models.get_usage_list_schema import GetUsageListSchema

        return await self.request_adapter.send_async(request_info, GetUsageListSchema, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[UsageRecordsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Response is sorted by createdAt in ascending order. The pagination is cursor based.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> UsageRecordsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: UsageRecordsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return UsageRecordsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class UsageRecordsRequestBuilderGetQueryParameters():
        """
        Response is sorted by createdAt in ascending order. The pagination is cursor based.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "meter_slug":
                return "meterSlug"
            if original_name == "after":
                return "after"
            if original_name == "before":
                return "before"
            if original_name == "limit":
                return "limit"
            if original_name == "owner":
                return "owner"
            if original_name == "sort":
                return "sort"
            if original_name == "status":
                return "status"
            return original_name
        
        after: Optional[str] = None

        before: Optional[str] = None

        # The number of records returned in a response. Value between 1 and 100. Defaults to 25.
        limit: Optional[int] = None

        meter_slug: Optional[str] = None

        # Owner ID or value to filter usage records by.
        owner: Optional[str] = None

        sort: Optional[GetSortQueryParameterType] = None

        status: list[GetStatusQueryParameterType] = field(default_factory=list)

    
    @dataclass
    class UsageRecordsRequestBuilderGetRequestConfiguration(RequestConfiguration[UsageRecordsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

