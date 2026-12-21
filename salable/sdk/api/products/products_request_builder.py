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
    from ...models.boolean_string import BooleanString
    from ...models.create_product_request_schema import CreateProductRequestSchema
    from ...models.create_product_response_schema import CreateProductResponseSchema
    from ...models.error_response_body import ErrorResponseBody
    from ...models.get_product_list_schema import GetProductListSchema
    from .copy_to_live_mode.copy_to_live_mode_request_builder import CopyToLiveModeRequestBuilder
    from .export.export_request_builder import ExportRequestBuilder
    from .get_expand_query_parameter_type import GetExpandQueryParameterType
    from .import_.import_request_builder import ImportRequestBuilder
    from .item.products_item_request_builder import ProductsItemRequestBuilder

class ProductsRequestBuilder(BaseRequestBuilder):
    """
    Builds and executes requests for operations under /api/products
    """
    def __init__(self,request_adapter: RequestAdapter, path_parameters: Union[str, dict[str, Any]]) -> None:
        """
        Instantiates a new ProductsRequestBuilder and sets the default values.
        param path_parameters: The raw url or the url-template parameters for the request.
        param request_adapter: The request adapter to use to execute the requests.
        Returns: None
        """
        super().__init__(request_adapter, "{+baseurl}/api/products{?after*,before*,expand,includeArchived*,limit*,search*,sort*}", path_parameters)
    
    def by_id(self,id: str) -> ProductsItemRequestBuilder:
        """
        Gets an item from the salable.sdk.api.products.item collection
        param id: Resource ID
        Returns: ProductsItemRequestBuilder
        """
        if id is None:
            raise TypeError("id cannot be null.")
        from .item.products_item_request_builder import ProductsItemRequestBuilder

        url_tpl_params = get_path_parameters(self.path_parameters)
        url_tpl_params["id"] = id
        return ProductsItemRequestBuilder(self.request_adapter, url_tpl_params)
    
    async def get(self,request_configuration: Optional[RequestConfiguration[ProductsRequestBuilderGetQueryParameters]] = None) -> Optional[GetProductListSchema]:
        """
        Returns a list of your products. By default, products are sorted by `createdAt` in descending order.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[GetProductListSchema]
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
        from ...models.get_product_list_schema import GetProductListSchema

        return await self.request_adapter.send_async(request_info, GetProductListSchema, error_mapping)
    
    async def post(self,body: CreateProductRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> Optional[CreateProductResponseSchema]:
        """
        Creates a new product.
        param body: The request body
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: Optional[CreateProductResponseSchema]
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
        from ...models.create_product_response_schema import CreateProductResponseSchema

        return await self.request_adapter.send_async(request_info, CreateProductResponseSchema, error_mapping)
    
    def to_get_request_information(self,request_configuration: Optional[RequestConfiguration[ProductsRequestBuilderGetQueryParameters]] = None) -> RequestInformation:
        """
        Returns a list of your products. By default, products are sorted by `createdAt` in descending order.
        param request_configuration: Configuration for the request such as headers, query parameters, and middleware options.
        Returns: RequestInformation
        """
        request_info = RequestInformation(Method.GET, self.url_template, self.path_parameters)
        request_info.configure(request_configuration)
        request_info.headers.try_add("Accept", "application/json")
        return request_info
    
    def to_post_request_information(self,body: CreateProductRequestSchema, request_configuration: Optional[RequestConfiguration[QueryParameters]] = None) -> RequestInformation:
        """
        Creates a new product.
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
    
    def with_url(self,raw_url: str) -> ProductsRequestBuilder:
        """
        Returns a request builder with the provided arbitrary URL. Using this method means any other path or query parameters are ignored.
        param raw_url: The raw URL to use for the request builder.
        Returns: ProductsRequestBuilder
        """
        if raw_url is None:
            raise TypeError("raw_url cannot be null.")
        return ProductsRequestBuilder(self.request_adapter, raw_url)
    
    @property
    def copy_to_live_mode(self) -> CopyToLiveModeRequestBuilder:
        """
        The copyToLiveMode property
        """
        from .copy_to_live_mode.copy_to_live_mode_request_builder import CopyToLiveModeRequestBuilder

        return CopyToLiveModeRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def export(self) -> ExportRequestBuilder:
        """
        The export property
        """
        from .export.export_request_builder import ExportRequestBuilder

        return ExportRequestBuilder(self.request_adapter, self.path_parameters)
    
    @property
    def import_(self) -> ImportRequestBuilder:
        """
        The import property
        """
        from .import_.import_request_builder import ImportRequestBuilder

        return ImportRequestBuilder(self.request_adapter, self.path_parameters)
    
    @dataclass
    class ProductsRequestBuilderGetQueryParameters():
        """
        Returns a list of your products. By default, products are sorted by `createdAt` in descending order.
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
            if original_name == "after":
                return "after"
            if original_name == "before":
                return "before"
            if original_name == "expand":
                return "expand"
            if original_name == "limit":
                return "limit"
            if original_name == "search":
                return "search"
            if original_name == "sort":
                return "sort"
            return original_name
        
        # Return records after this cursor for forward pagination. Use the `nextCursor` from a previous response.
        after: Optional[str] = None

        # Return records before this cursor for backwards pagination. Use the `previousCursor` from a previous response.
        before: Optional[str] = None

        # Expand related resources inline. Accepts a comma-separated list. Supported values: `plans`, `settings`.
        expand: list[GetExpandQueryParameterType] = field(default_factory=list)

        # When set to `true`, includes archived products in the results. Defaults to `false`.
        include_archived: Optional[BooleanString] = None

        # The number of records returned in a response. Value between 1 and 100. Defaults to 25.
        limit: Optional[int] = None

        # Filter products by name.
        search: Optional[str] = None

        # Sort results by a field and direction. Supported values: name:asc, name:desc, id:asc, id:desc, createdAt:asc, createdAt:desc, updatedAt:asc, updatedAt:desc.
        sort: Optional[str] = None

    
    @dataclass
    class ProductsRequestBuilderGetRequestConfiguration(RequestConfiguration[ProductsRequestBuilderGetQueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    
    @dataclass
    class ProductsRequestBuilderPostRequestConfiguration(RequestConfiguration[QueryParameters]):
        """
        Configuration for the request such as headers, query parameters, and middleware options.
        """
        warn("This class is deprecated. Please use the generic RequestConfiguration class generated by the generator.", DeprecationWarning)
    

