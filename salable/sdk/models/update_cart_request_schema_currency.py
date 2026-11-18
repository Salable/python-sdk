from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_cart_request_schema_currency_member1 import UpdateCartRequestSchema_currencyMember1

@dataclass
class UpdateCartRequestSchema_currency(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes str, UpdateCartRequestSchema_currencyMember1
    """
    # Composed type representation for type str
    string: Optional[str] = None
    # Composed type representation for type UpdateCartRequestSchema_currencyMember1
    update_cart_request_schema_currency_member1: Optional[UpdateCartRequestSchema_currencyMember1] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateCartRequestSchema_currency:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateCartRequestSchema_currency
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = UpdateCartRequestSchema_currency()
        if string_value := parse_node.get_str_value():
            result.string = string_value
        else:
            from .update_cart_request_schema_currency_member1 import UpdateCartRequestSchema_currencyMember1

            result.update_cart_request_schema_currency_member1 = UpdateCartRequestSchema_currencyMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_cart_request_schema_currency_member1 import UpdateCartRequestSchema_currencyMember1

        if self.update_cart_request_schema_currency_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.update_cart_request_schema_currency_member1)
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
            writer.write_object_value(None, self.update_cart_request_schema_currency_member1)
    

