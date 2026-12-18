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
    from ...models.get_subscription_plan_list_schema import GetSubscriptionPlanListSchema
    from .get_expand_query_parameter_type import GetExpandQueryParameterType
    from .get_status_query_parameter_type import GetStatusQueryParameterType
    from .item.subscription_plans_item_request_builder import SubscriptionPlansItemRequestBuilder

class SubscriptionPlansRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/subscription-plans
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new SubscriptionPlansRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/subscription-plans{?after*,before*,expand,limit*,owner*,plans,status*}", path_parameters)
    
    def by_id(self,id: str) -> SubscriptionPlansItemRequestBuilder:
        """
        Gets an item from the salable.sdk.api.subscriptionPlans.item collection
        param id: Resource ID
        Returns: SubscriptionPlansItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.subscription_plans_item_request_builder import SubscriptionPlansItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return SubscriptionPlansItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[SubscriptionPlansRequestBuilderGetQueryParameters]] = None) -> Optional[GetSubscriptionPlanListSchema]:
        """
        Returns a list of subscription plans. Each subscription plan represents a plan that a subscription is currently enrolled in. Subscription plans are returned sorted by creation date, with the most recently created appearing first.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetSubscriptionPlanListSchema]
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
        from ...models.get_subscription_plan_list_schema import GetSubscriptionPlanListSchema

        return await self.request_adapter.send_async(request_info, GetSubscriptionPlanListSchema, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[SubscriptionPlansRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Returns a list of subscription plans. Each subscription plan represents a plan that a subscription is currently enrolled in. Subscription plans are returned sorted by creation date, with the most recently created appearing first.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def with_url(self,raw_url: str) -> SubscriptionPlansRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: SubscriptionPlansRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return SubscriptionPlansRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class SubscriptionPlansRequestBuilderGetQueryParameters():
        """
        Returns a list of subscription plans. Each subscription plan represents a plan that a subscription is currently enrolled in. Subscription plans are returned sorted by creation date, with the most recently created appearing first.
        """
        # Return records after this cursor for forward pagination. Use the `nextCursor` from a previous response.
        after: Optional[str] = None

        # Return records before this cursor for backwards pagination. Use the `previousCursor` from a previous response.
        before: Optional[str] = None

        # Expand related resources inline. Accepts a comma-separated list. Supported values: `subscriptionPlanLineItems`, `plan`.
        expand: list[GetExpandQueryParameterType] = field(default_factory=list)

        # The number of records returned in a response. Value between 1 and 100. Defaults to 25.
        limit: Optional[int] = None

        # Returns only subscription plans belonging to this owner ID or value.
        owner: Optional[str] = None

        # Accepts a comma-separated list of plan IDs. Returns subscription plans linked to any of the specified plan IDs.
        plans: Optional[list[str]] = None

        # Defaults to `active`.
        status: Optional[GetStatusQueryParameterType] = None

    
    @dataclass
    class SubscriptionPlansRequestBuilderGetRequestConfiguration(RequestConfiguration[SubscriptionPlansRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

