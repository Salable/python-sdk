from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_token_balance_list_schema_data_records import GetTokenBalanceListSchema_data_records

@dataclass
class GetTokenBalanceListSchema_data(Parsable):
    # The balance property
    balance: Optional[float] = None
    # The records property
    records: Optional[list[GetTokenBalanceListSchema_data_records]] = None
    # The token property
    token: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetTokenBalanceListSchema_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetTokenBalanceListSchema_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetTokenBalanceListSchema_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_token_balance_list_schema_data_records import GetTokenBalanceListSchema_data_records

        from .get_token_balance_list_schema_data_records import GetTokenBalanceListSchema_data_records

        fields: dict[str, Callable[[Any], None]] = {
            "balance": lambda n : setattr(self, 'balance', n.get_float_value()),
            "records": lambda n : setattr(self, 'records', n.get_collection_of_object_values(GetTokenBalanceListSchema_data_records)),
            "token": lambda n : setattr(self, 'token', n.get_str_value()),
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
        writer.write_float_value("balance", self.balance)
        writer.write_collection_of_object_values("records", self.records)
        writer.write_str_value("token", self.token)
    

