from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union
from warnings import warn

if TYPE_CHECKING:
    from .update_group_request_schema_grantees import UpdateGroupRequestSchema_grantees

@dataclass
class UpdateGroupRequestSchema(Parsable):
    # The grantees property
    grantees: Optional[list[UpdateGroupRequestSchema_grantees]] = None
    # Deprecated: this property is no longer required and will be removed in the next API version.
    id: Optional[str] = None
    # The name property
    name: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateGroupRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateGroupRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateGroupRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_group_request_schema_grantees import UpdateGroupRequestSchema_grantees

        from .update_group_request_schema_grantees import UpdateGroupRequestSchema_grantees

        fields: dict[str, Callable[[Any], None]] = {
            "grantees": lambda n : setattr(self, 'grantees', n.get_collection_of_object_values(UpdateGroupRequestSchema_grantees)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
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
        writer.write_collection_of_object_values("grantees", self.grantees)
        writer.write_str_value("id", self.id)
        writer.write_str_value("name", self.name)
    

