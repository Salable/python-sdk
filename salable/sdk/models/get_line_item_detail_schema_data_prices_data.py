from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class GetLineItemDetailSchema_data_prices_data(Parsable):
    # The archivedAt property
    archived_at: Optional[str] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The intervalCount property
    interval_count: Optional[int] = None
    # The lineItemId property
    line_item_id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The stripePriceId property
    stripe_price_id: Optional[str] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetLineItemDetailSchema_data_prices_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetLineItemDetailSchema_data_prices_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetLineItemDetailSchema_data_prices_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "archivedAt": lambda n : setattr(self, 'archived_at', n.get_str_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "intervalCount": lambda n : setattr(self, 'interval_count', n.get_int_value()),
            "lineItemId": lambda n : setattr(self, 'line_item_id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "stripePriceId": lambda n : setattr(self, 'stripe_price_id', n.get_str_value()),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_str_value()),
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
        writer.write_str_value("archivedAt", self.archived_at)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_int_value("intervalCount", self.interval_count)
        writer.write_str_value("lineItemId", self.line_item_id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_str_value("stripePriceId", self.stripe_price_id)
        writer.write_str_value("updatedAt", self.updated_at)
    

