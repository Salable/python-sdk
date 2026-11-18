from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_product_request_schema_settings import UpdateProductRequestSchema_settings

@dataclass
class UpdateProductRequestSchema(Parsable):
    # Whether the product is active. When `false`, the product and its plans will not be available for new subscriptions.
    is_active: Optional[bool] = None
    # The name of the product.
    name: Optional[str] = None
    # Product settings to update.
    settings: Optional[UpdateProductRequestSchema_settings] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateProductRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateProductRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateProductRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_product_request_schema_settings import UpdateProductRequestSchema_settings

        from .update_product_request_schema_settings import UpdateProductRequestSchema_settings

        fields: dict[str, Callable[[Any], None]] = {
            "isActive": lambda n : setattr(self, 'is_active', n.get_bool_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "settings": lambda n : setattr(self, 'settings', n.get_object_value(UpdateProductRequestSchema_settings)),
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
        writer.write_bool_value("isActive", self.is_active)
        writer.write_str_value("name", self.name)
        writer.write_object_value("settings", self.settings)
    

