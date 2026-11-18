from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .create_api_key_response_schema_data_type import CreateApiKeyResponseSchema_data_type

@dataclass
class CreateApiKeyResponseSchema_data(Parsable):
    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The type property
    type: Optional[CreateApiKeyResponseSchema_data_type] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    # The value property
    value: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateApiKeyResponseSchema_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateApiKeyResponseSchema_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateApiKeyResponseSchema_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .create_api_key_response_schema_data_type import CreateApiKeyResponseSchema_data_type

        from .create_api_key_response_schema_data_type import CreateApiKeyResponseSchema_data_type

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_object_value(CreateApiKeyResponseSchema_data_type)),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_str_value()),
            "value": lambda n : setattr(self, 'value', n.get_str_value()),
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
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_object_value("type", self.type)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_str_value("value", self.value)
    

