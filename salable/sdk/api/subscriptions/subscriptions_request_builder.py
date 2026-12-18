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
    from ...models.create_salable_only_subscription_request_schema import CreateSalableOnlySubscriptionRequestSchema
    from ...models.create_salable_only_subscription_response_schema import CreateSalableOnlySubscriptionResponseSchema
    from ...models.error_response_body import ErrorResponseBody
    from ...models.get_subscription_list_schema import GetSubscriptionListSchema
    from .batch.batch_request_builder import BatchRequestBuilder
    from .get_expand_query_parameter_type import GetExpandQueryParameterType
    from .item.subscriptions_item_request_builder import SubscriptionsItemRequestBuilder

class SubscriptionsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/subscriptions
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new SubscriptionsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/subscriptions{?after*,before*,expand,id*,limit*,owner*,plans,price*,priceId*,products,search*,sort*,status*,stripePrice*,stripePriceId*}", path_parameters)
    
    def by_id(self,id: str) -> SubscriptionsItemRequestBuilder:
        """
        Gets an item from the salable.sdk.api.subscriptions.item collection
        param id: Resource ID
        Returns: SubscriptionsItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.subscriptions_item_request_builder import SubscriptionsItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return SubscriptionsItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[SubscriptionsRequestBuilderGetQueryParameters]] = None) -> Optional[GetSubscriptionListSchema]:
        """
        Returns a list of your subscriptions. By default, subscriptions are sorted by creation date in descending order.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetSubscriptionListSchema]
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
        from ...models.get_subscription_list_schema import GetSubscriptionListSchema

        return await self.request_adapter.send_async(request_info, GetSubscriptionListSchema, error_mapping)
    
    async def post(self,body: CreateSalableOnlySubscriptionRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CreateSalableOnlySubscriptionResponseSchema]:
        """
        Creates a Salable Only Subscription
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CreateSalableOnlySubscriptionResponseSchema]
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
            "409": ErrorResponseBody,
            "429": ErrorResponseBody,
            "500": ErrorResponseBody,
        }
        if not self.request_adapter:
            raise Exception("Http core is null") 
        from ...models.create_salable_only_subscription_response_schema import CreateSalableOnlySubscriptionResponseSchema

        return await self.request_adapter.send_async(request_info, CreateSalableOnlySubscriptionResponseSchema, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[SubscriptionsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Returns a list of your subscriptions. By default, subscriptions are sorted by creation date in descending order.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: CreateSalableOnlySubscriptionRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Creates a Salable Only Subscription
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
    
    def with_url(self,raw_url: str) -> SubscriptionsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: SubscriptionsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return SubscriptionsRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def batch(self) -> BatchRequestBuilder:
        """
        The batch property
        """
        from .batch.batch_request_builder import BatchRequestBuilder

        return BatchRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class SubscriptionsRequestBuilderGetQueryParameters():
        """
        Returns a list of your subscriptions. By default, subscriptions are sorted by creation date in descending order.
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
            if original_name == "stripe_price":
                return "stripePrice"
            if original_name == "stripe_price_id":
                return "stripePriceId"
            if original_name == "after":
                return "after"
            if original_name == "before":
                return "before"
            if original_name == "expand":
                return "expand"
            if original_name == "id":
                return "id"
            if original_name == "limit":
                return "limit"
            if original_name == "owner":
                return "owner"
            if original_name == "plans":
                return "plans"
            if original_name == "price":
                return "price"
            if original_name == "products":
                return "products"
            if original_name == "search":
                return "search"
            if original_name == "sort":
                return "sort"
            if original_name == "status":
                return "status"
            return original_name
        
        # Return records after this cursor for forward pagination. Use the `nextCursor` from a previous response.
        after: Optional[str] = None

        # Return records before this cursor for backwards pagination. Use the `previousCursor` from a previous response.
        before: Optional[str] = None

        # Expand related resources inline. Accepts a comma-separated list. Supported values: `owner`, `subscriptionPlans`.
        expand: list[GetExpandQueryParameterType] = field(default_factory=list)

        # Returns only the subscription with this exact ID.
        id: Optional[str] = None

        # The number of records returned in a response. Value between 1 and 100. Defaults to 25.
        limit: Optional[int] = None

        # Returns only subscriptions belonging to this owner ID or value.
        owner: Optional[str] = None

        # Accepts a comma-separated list of plan IDs. Returns subscriptions that include any of the specified plan IDs.
        plans: Optional[list[str]] = None

        # Returns subscriptions that include a subscription plan line item linked to this price ID.
        price: Optional[str] = None

        # Deprecated: use `price` instead.
        price_id: Optional[str] = None

        # Accepts a comma-separated list of product IDs. Returns subscriptions that include a plan belonging to any of the specified product IDs.
        products: Optional[list[str]] = None

        # Search across subscription IDs, Stripe subscription IDs, owner values, plan IDs, plan names, product IDs, product names, price IDs, and Stripe price IDs.
        search: Optional[str] = None

        # Sort results by a field and direction. Supported values: id:asc, id:desc, stripeSubscriptionId:asc, stripeSubscriptionId:desc, owner:asc, owner:desc, status:asc, status:desc, cancelAtPeriodEnd:asc, cancelAtPeriodEnd:desc, createdAt:asc, createdAt:desc, updatedAt:asc, updatedAt:desc.
        sort: Optional[str] = None

        # Accepts a comma-separated list of statuses (eg `active,canceled`).
        status: Optional[str] = None

        # Returns subscriptions that include a subscription plan line item with this Stripe price ID.
        stripe_price: Optional[str] = None

        # Deprecated: use `stripePrice` instead.
        stripe_price_id: Optional[str] = None

    
    @dataclass
    class SubscriptionsRequestBuilderGetRequestConfiguration(RequestConfiguration[SubscriptionsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class SubscriptionsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

