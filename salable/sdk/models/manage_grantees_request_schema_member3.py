from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class ManageGranteesRequestSchemaMember3(Parsable):
    # The granteeId property
    grantee_id: Optional[str] = None
    # The name property
    name: Optional[str] = None
    # The newGranteeId property
    new_grantee_id: Optional[str] = None
    # The type property
    type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ManageGranteesRequestSchemaMember3:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ManageGranteesRequestSchemaMember3
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ManageGranteesRequestSchemaMember3()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "granteeId": lambda n : setattr(self, 'grantee_id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "newGranteeId": lambda n : setattr(self, 'new_grantee_id', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_str_value()),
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
        writer.write_str_value("granteeId", self.grantee_id)
        writer.write_str_value("name", self.name)
        writer.write_str_value("newGranteeId", self.new_grantee_id)
        writer.write_str_value("type", self.type)
    

