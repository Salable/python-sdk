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
    from ...models.create_cart_item_request_schema import CreateCartItemRequestSchema
    from ...models.create_cart_item_response_schema import CreateCartItemResponseSchema
    from ...models.error_response_body import ErrorResponseBody
    from .item.cart_items_item_request_builder import CartItemsItemRequestBuilder

class CartItemsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/cart-items
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new CartItemsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/cart-items", path_parameters)
    
    def by_id(self,id: str) -> CartItemsItemRequestBuilder:
        """
        Gets an item from the salable.sdk.api.cartItems.item collection
        param id: Resource ID
        Returns: CartItemsItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.cart_items_item_request_builder import CartItemsItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return CartItemsItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def post(self,body: CreateCartItemRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CreateCartItemResponseSchema]:
        """
        Adds a plan to an existing cart. Each cart item represents one plan a customer intends to purchase.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CreateCartItemResponseSchema]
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
        from ...models.create_cart_item_response_schema import CreateCartItemResponseSchema

        return await self.request_adapter.send_async(request_info, CreateCartItemResponseSchema, error_mapping)
    
    def to_post_request_information(self,body: CreateCartItemRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Adds a plan to an existing cart. Each cart item represents one plan a customer intends to purchase.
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
    
    def with_url(self,raw_url: str) -> CartItemsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: CartItemsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return CartItemsRequestBuilder(self.request_adapter, raw_url)
    
    @dataclass
    class CartItemsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

