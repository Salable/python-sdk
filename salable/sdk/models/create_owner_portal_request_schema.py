from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .create_owner_portal_request_schema_features import CreateOwnerPortalRequestSchema_features

@dataclass
class CreateOwnerPortalRequestSchema(Parsable):
    # The portal features to enable for this session.
    features: Optional[CreateOwnerPortalRequestSchema_features] = None
    # The URL to redirect customers to after they have finished managing their subscription in the portal.
    return_url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateOwnerPortalRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateOwnerPortalRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateOwnerPortalRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .create_owner_portal_request_schema_features import CreateOwnerPortalRequestSchema_features

        from .create_owner_portal_request_schema_features import CreateOwnerPortalRequestSchema_features

        fields: dict[str, Callable[[Any], None]] = {
            "features": lambda n : setattr(self, 'features', n.get_object_value(CreateOwnerPortalRequestSchema_features)),
            "returnUrl": lambda n : setattr(self, 'return_url', n.get_str_value()),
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
        writer.write_object_value("features", self.features)
        writer.write_str_value("returnUrl", self.return_url)
    

