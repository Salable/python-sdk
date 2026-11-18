from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .grantees import Grantees

@dataclass
class CreateGroupRequestSchema(Parsable):
    # Create new or connect existing grantees to the group. To connect an existing grantee use it's granteeId value.
    grantees: Optional[list[Grantees]] = None
    # The name property
    name: Optional[str] = None
    # The owner property
    owner: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateGroupRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateGroupRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateGroupRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .grantees import Grantees

        from .grantees import Grantees

        fields: dict[str, Callable[[Any], None]] = {
            "grantees": lambda n : setattr(self, 'grantees', n.get_collection_of_object_values(Grantees)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "owner": lambda n : setattr(self, 'owner', n.get_str_value()),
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
        writer.write_str_value("name", self.name)
        writer.write_str_value("owner", self.owner)
    

