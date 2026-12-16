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
    from ...models.create_cart_request_schema import CreateCartRequestSchema
    from ...models.create_cart_response_schema import CreateCartResponseSchema
    from ...models.error_response_body import ErrorResponseBody
    from ...models.get_cart_list_schema import GetCartListSchema
    from .batch.batch_request_builder import BatchRequestBuilder
    from .get_expand_query_parameter_type import GetExpandQueryParameterType
    from .get_status_query_parameter_type import GetStatusQueryParameterType
    from .item.carts_item_request_builder import CartsItemRequestBuilder

class CartsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/carts
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new CartsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/carts{?after*,before*,expand,limit*,owner,ownerId,search*,sort*,status}", path_parameters)
    
    def by_id(self,id: str) -> CartsItemRequestBuilder:
        """
        Gets an item from the salable.sdk.api.carts.item collection
        param id: Resource ID
        Returns: CartsItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.carts_item_request_builder import CartsItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return CartsItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[CartsRequestBuilderGetQueryParameters]] = None) -> Optional[GetCartListSchema]:
        """
        Returns a list of active carts. By default, carts are sorted by creation date in descending order.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetCartListSchema]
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
        from ...models.get_cart_list_schema import GetCartListSchema

        return await self.request_adapter.send_async(request_info, GetCartListSchema, error_mapping)
    
    async def post(self,body: CreateCartRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CreateCartResponseSchema]:
        """
        Creates a new Cart for the specified owner. A Cart supports multi-Plan purchases on a single Subscription which enables plugin and add-on pricing models. Carts may also be created without a grantee, this allows customer to assemble a purchase before signing up; the Cart can then be attached to their account at sign-in.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CreateCartResponseSchema]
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
        from ...models.create_cart_response_schema import CreateCartResponseSchema

        return await self.request_adapter.send_async(request_info, CreateCartResponseSchema, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[CartsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Returns a list of active carts. By default, carts are sorted by creation date in descending order.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: CreateCartRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Creates a new Cart for the specified owner. A Cart supports multi-Plan purchases on a single Subscription which enables plugin and add-on pricing models. Carts may also be created without a grantee, this allows customer to assemble a purchase before signing up; the Cart can then be attached to their account at sign-in.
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
    
    def with_url(self,raw_url: str) -> CartsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: CartsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return CartsRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def batch(self) -> BatchRequestBuilder:
        """
        The batch property
        """
        from .batch.batch_request_builder import BatchRequestBuilder

        return BatchRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class CartsRequestBuilderGetQueryParameters():
        """
        Returns a list of active carts. By default, carts are sorted by creation date in descending order.
        """
        def get_query_parameter(self,original_name: str) -> str:
            """
            Maps the query parameters names to their encoded names for the URI template parsing.
            param original_name: The original query parameter name in the class.
            Returns: str
            """
            if original_name is None:
                raise TypeError("original_name cannot be null.")
            if original_name == "owner_id":
                return "ownerId"
            if original_name == "after":
                return "after"
            if original_name == "before":
                return "before"
            if original_name == "expand":
                return "expand"
            if original_name == "limit":
                return "limit"
            if original_name == "owner":
                return "owner"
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

        # Expand related resources inline. Accepts a comma-separated list. Supported values: `owner`.
        expand: list[GetExpandQueryParameterType] = field(default_factory=list)

        # The number of records returned in a response. Value between 1 and 100. Defaults to 25.
        limit: Optional[int] = None

        # Filter by owner ID. Accepts a comma-separated list of owner IDs.
        owner: Optional[list[str]] = None

        # Deprecated: use `owner` instead.
        owner_id: Optional[list[str]] = None

        # Search carts by ID.
        search: Optional[str] = None

        # Sort results by a field and direction. Supported values: id:asc, id:desc, owner:asc, owner:desc, createdAt:asc, createdAt:desc, updatedAt:asc, updatedAt:desc, status:asc, status:desc.
        sort: Optional[str] = None

        # Filter by cart status. Accepts a comma-separated list. One of `active`, `abandoned`, `complete`.
        status: list[GetStatusQueryParameterType] = field(default_factory=list)

    
    @dataclass
    class CartsRequestBuilderGetRequestConfiguration(RequestConfiguration[CartsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class CartsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

