from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .data_settings_product_id_member1 import DataSettings_productIdMember1

@dataclass
class DataSettings_productId(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes DataSettings_productIdMember1, str
    """
    # Composed type representation for type DataSettings_productIdMember1
    data_settings_product_id_member1: Optional[DataSettings_productIdMember1] = None
    # Composed type representation for type str
    string: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DataSettings_productId:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DataSettings_productId
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = DataSettings_productId()
        if string_value := parse_node.get_str_value():
            result.string = string_value
        else:
            from .data_settings_product_id_member1 import DataSettings_productIdMember1

            result.data_settings_product_id_member1 = DataSettings_productIdMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .data_settings_product_id_member1 import DataSettings_productIdMember1

        if self.data_settings_product_id_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.data_settings_product_id_member1)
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
            writer.write_object_value(None, self.data_settings_product_id_member1)
    

