from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class GetSubscriptionInvoicesSchema_data_lines_data_price_recurring(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The interval property
    interval: Optional[str] = None
    # The interval_count property
    interval_count: Optional[int] = None
    # The usage_type property
    usage_type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionInvoicesSchema_data_lines_data_price_recurring:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionInvoicesSchema_data_lines_data_price_recurring
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionInvoicesSchema_data_lines_data_price_recurring()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "interval": lambda n : setattr(self, 'interval', n.get_str_value()),
            "interval_count": lambda n : setattr(self, 'interval_count', n.get_int_value()),
            "usage_type": lambda n : setattr(self, 'usage_type', n.get_str_value()),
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
        writer.write_str_value("interval", self.interval)
        writer.write_int_value("interval_count", self.interval_count)
        writer.write_str_value("usage_type", self.usage_type)
        writer.write_additional_data_value(self.additional_data)
    

