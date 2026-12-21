from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .cart_update_metadata import CartUpdateMetadata

@dataclass
class CartItemUpdate(Parsable):
    # The granteeId property
    grantee_id: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The metadata property
    metadata: Optional[CartUpdateMetadata] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CartItemUpdate:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CartItemUpdate
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CartItemUpdate()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .cart_update_metadata import CartUpdateMetadata

        from .cart_update_metadata import CartUpdateMetadata

        fields: dict[str, Callable[[Any], None]] = {
            "granteeId": lambda n : setattr(self, 'grantee_id', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "metadata": lambda n : setattr(self, 'metadata', n.get_object_value(CartUpdateMetadata)),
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
        writer.write_str_value("id", self.id)
        writer.write_object_value("metadata", self.metadata)
    

