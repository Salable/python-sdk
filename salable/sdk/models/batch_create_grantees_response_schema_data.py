from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class BatchCreateGranteesResponseSchema_data(Parsable):
    # The number of duplicate or existing grantees that were not created.
    skipped: Optional[float] = None
    # The number of grantees that were created.
    succeeded: Optional[float] = None
    # The number of grantees submitted in the request.
    total: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BatchCreateGranteesResponseSchema_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BatchCreateGranteesResponseSchema_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BatchCreateGranteesResponseSchema_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "skipped": lambda n : setattr(self, 'skipped', n.get_float_value()),
            "succeeded": lambda n : setattr(self, 'succeeded', n.get_float_value()),
            "total": lambda n : setattr(self, 'total', n.get_float_value()),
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
        writer.write_float_value("skipped", self.skipped)
        writer.write_float_value("succeeded", self.succeeded)
        writer.write_float_value("total", self.total)
    

