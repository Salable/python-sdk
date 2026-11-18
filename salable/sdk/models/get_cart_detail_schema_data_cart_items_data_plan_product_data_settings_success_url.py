from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_success_url_member1 import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrlMember1

@dataclass
class GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrl(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrlMember1, str
    """
    # Composed type representation for type GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrlMember1
    get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_success_url_member1: Optional[GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrlMember1] = None
    # Composed type representation for type str
    string: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrl:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrl
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrl()
        if string_value := parse_node.get_str_value():
            result.string = string_value
        else:
            from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_success_url_member1 import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrlMember1

            result.get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_success_url_member1 = GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrlMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_success_url_member1 import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrlMember1

        if self.get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_success_url_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_success_url_member1)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        if self.string:
            writer.write_str_value(None, self.string)
        else:
            writer.write_object_value(None, self.get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_success_url_member1)
    

