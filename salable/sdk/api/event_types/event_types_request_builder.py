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
    from ...models.get_event_type_list_schema import GetEventTypeListSchema

class EventTypesRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/event-types
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new EventTypesRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/event-types{?after*,before*,limit*,webhook*}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[EventTypesRequestBuilderGetQueryParameters]] = None) -> Optional[GetEventTypeListSchema]:
        """
        Returns a list of event types subscribed to by a webhook. They are sorted by `createdAt`, with the most recently created appearing first.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetEventTypeListSchema]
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
        from ...models.get_event_type_list_schema import GetEventTypeListSchema

        return await self.request_adapter.send_async(request_info, GetEventTypeListSchema, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[EventTypesRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Returns a list of event types subscribed to by a webhook. They are sorted by `createdAt`, with the most recently created appearing first.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> EventTypesRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: EventTypesRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return EventTypesRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class EventTypesRequestBuilderGetQueryParameters():
        """
        Returns a list of event types subscribed to by a webhook. They are sorted by `createdAt`, with the most recently created appearing first.
        """
        # Return records after this cursor for forward pagination. Use the `nextCursor` from a previous response.
        after: Optional[str] = None

        # Return records before this cursor for backwards pagination. Use the `previousCursor` from a previous response.
        before: Optional[str] = None

        # The number of records returned in a response. Value between 1 and 100. Defaults to 25.
        limit: Optional[int] = None

        # Returns only event types linked to this webhook ID.
        webhook: Optional[str] = None

    
    @dataclass
    class EventTypesRequestBuilderGetRequestConfiguration(RequestConfiguration[EventTypesRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

