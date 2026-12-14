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
    from ...models.get_destination_list_schema import GetDestinationListSchema
    from .item.destinations_item_request_builder import DestinationsItemRequestBuilder

class DestinationsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/destinations
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new DestinationsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/destinations{?after*,before*,event*,eventId*,limit*}", path_parameters)
    
    def by_id(self,id: str) -> DestinationsItemRequestBuilder:
        """
        Gets an item from the salable.sdk.api.destinations.item collection
        param id: Resource ID
        Returns: DestinationsItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.destinations_item_request_builder import DestinationsItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return DestinationsItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[DestinationsRequestBuilderGetQueryParameters]] = None) -> Optional[GetDestinationListSchema]:
        """
        A paginated endpoint that returns a list of event destinations.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetDestinationListSchema]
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
        from ...models.get_destination_list_schema import GetDestinationListSchema

        return await self.request_adapter.send_async(request_info, GetDestinationListSchema, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[DestinationsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        A paginated endpoint that returns a list of event destinations.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> DestinationsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: DestinationsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return DestinationsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class DestinationsRequestBuilderGetQueryParameters():
        """
        A paginated endpoint that returns a list of event destinations.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "event_id":
                return "eventId"
            if original_name == "after":
                return "after"
            if original_name == "before":
                return "before"
            if original_name == "event":
                return "event"
            if original_name == "limit":
                return "limit"
            return original_name
        
        after: Optional[str] = None

        before: Optional[str] = None

        # Returns only destinations linked to this event ID.
        event: Optional[str] = None

        # Deprecated: use `event` instead.
        event_id: Optional[str] = None

        # The number of records returned in a response. Value between 1 and 100. Defaults to 25.
        limit: Optional[int] = None

    
    @dataclass
    class DestinationsRequestBuilderGetRequestConfiguration(RequestConfiguration[DestinationsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

