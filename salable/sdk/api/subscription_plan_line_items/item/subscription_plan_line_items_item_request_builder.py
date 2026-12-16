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
    from ....models.error_response_body import ErrorResponseBody
    from ....models.get_subscription_plan_line_item_schema import GetSubscriptionPlanLineItemSchema
    from ....models.update_subscription_plan_line_item_schema import UpdateSubscriptionPlanLineItemSchema
    from .get_expand_query_parameter_type import GetExpandQueryParameterType
    from .sync.sync_request_builder import SyncRequestBuilder

class SubscriptionPlanLineItemsItemRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/subscription-plan-line-items/{id}
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new SubscriptionPlanLineItemsItemRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/subscription-plan-line-items/{id}{?expand}", path_parameters)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[SubscriptionPlanLineItemsItemRequestBuilderGetQueryParameters]] = None) -> Optional[GetSubscriptionPlanLineItemSchema]:
        """
        Retrieves the details of a subscription plan line item.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetSubscriptionPlanLineItemSchema]
        """
        request_info = self.to_get_request_information(
            request_configuration
        )
        from ....models.error_response_body import ErrorResponseBody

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
        from ....models.get_subscription_plan_line_item_schema import GetSubscriptionPlanLineItemSchema

        return await self.request_adapter.send_async(request_info, GetSubscriptionPlanLineItemSchema, error_mapping)
    
    async def put(self,body: UpdateSubscriptionPlanLineItemSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> None:
        """
        Updates the quantity of a subscription plan line item. The new quantity must be within the line item's configured minimum and maximum bounds, and cannot be lower than the current number of grantees on the attached group. For Stripe subscriptions, a proration behaviour must be specified.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: None
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = self.to_put_request_information(
            body, request_configuration
        )
        from ....models.error_response_body import ErrorResponseBody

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
        return await self.request_adapter.send_no_response_content_async(request_info, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[SubscriptionPlanLineItemsItemRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Retrieves the details of a subscription plan line item.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_put_request_information(self,body: UpdateSubscriptionPlanLineItemSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Updates the quantity of a subscription plan line item. The new quantity must be within the line item's configured minimum and maximum bounds, and cannot be lower than the current number of grantees on the attached group. For Stripe subscriptions, a proration behaviour must be specified.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        if body is None:
            raise TypeError("body cannot be null.")
        request_info = RequestInformation(Method.PUT, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        request_info.set_content_from_parsable(self.request_adapter, "application/json", body)
        return request_info
    
    def with_url(self,raw_url: str) -> SubscriptionPlanLineItemsItemRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: SubscriptionPlanLineItemsItemRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return SubscriptionPlanLineItemsItemRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def sync(self) -> SyncRequestBuilder:
        """
        The sync property
        """
        from .sync.sync_request_builder import SyncRequestBuilder

        return SyncRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class SubscriptionPlanLineItemsItemRequestBuilderGetQueryParameters():
        """
        Retrieves the details of a subscription plan line item.
        """
        # Expand related resources inline. Accepts a comma-separated list. Supported values: `lineItem`, `subscriptionPlan`.
        expand: list[GetExpandQueryParameterType] = field(default_factory=list)

    
    @dataclass
    class SubscriptionPlanLineItemsItemRequestBuilderGetRequestConfiguration(RequestConfiguration[SubscriptionPlanLineItemsItemRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class SubscriptionPlanLineItemsItemRequestBuilderPutRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

