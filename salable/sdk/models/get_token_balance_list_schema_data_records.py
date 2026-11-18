from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_token_balance_list_schema_data_records_source import GetTokenBalanceListSchema_data_records_source

@dataclass
class GetTokenBalanceListSchema_data_records(Parsable):
    # The expiresAt property
    expires_at: Optional[str] = None
    # The recordId property
    record_id: Optional[str] = None
    # The remaining property
    remaining: Optional[float] = None
    # The source property
    source: Optional[GetTokenBalanceListSchema_data_records_source] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetTokenBalanceListSchema_data_records:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetTokenBalanceListSchema_data_records
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetTokenBalanceListSchema_data_records()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_token_balance_list_schema_data_records_source import GetTokenBalanceListSchema_data_records_source

        from .get_token_balance_list_schema_data_records_source import GetTokenBalanceListSchema_data_records_source

        fields: dict[str, Callable[[Any], None]] = {
            "expiresAt": lambda n : setattr(self, 'expires_at', n.get_str_value()),
            "recordId": lambda n : setattr(self, 'record_id', n.get_str_value()),
            "remaining": lambda n : setattr(self, 'remaining', n.get_float_value()),
            "source": lambda n : setattr(self, 'source', n.get_object_value(GetTokenBalanceListSchema_data_records_source)),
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
        writer.write_str_value("expiresAt", self.expires_at)
        writer.write_str_value("recordId", self.record_id)
        writer.write_float_value("remaining", self.remaining)
        writer.write_object_value("source", self.source)
    

