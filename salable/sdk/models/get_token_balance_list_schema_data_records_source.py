from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_token_balance_list_schema_data_records_source_type import GetTokenBalanceListSchema_data_records_source_type

@dataclass
class GetTokenBalanceListSchema_data_records_source(Parsable):
    # The id property
    id: Optional[str] = None
    # The itemId property
    item_id: Optional[str] = None
    # The type property
    type: Optional[GetTokenBalanceListSchema_data_records_source_type] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetTokenBalanceListSchema_data_records_source:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetTokenBalanceListSchema_data_records_source
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetTokenBalanceListSchema_data_records_source()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_token_balance_list_schema_data_records_source_type import GetTokenBalanceListSchema_data_records_source_type

        from .get_token_balance_list_schema_data_records_source_type import GetTokenBalanceListSchema_data_records_source_type

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "itemId": lambda n : setattr(self, 'item_id', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_object_value(GetTokenBalanceListSchema_data_records_source_type)),
        }
        return fields
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_str_value("id", self.id)
        writer.write_str_value("itemId", self.item_id)
        writer.write_object_value("type", self.type)
    

