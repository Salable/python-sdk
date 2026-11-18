from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data_tiers_data(Parsable):
    # The createdAt property
    created_at: Optional[str] = None
    # The currencyOptionId property
    currency_option_id: Optional[str] = None
    # The flatAmount property
    flat_amount: Optional[float] = None
    # The id property
    id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The unitAmount property
    unit_amount: Optional[float] = None
    # The upTo property
    up_to: Optional[str] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data_tiers_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data_tiers_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data_tiers_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "currencyOptionId": lambda n : setattr(self, 'currency_option_id', n.get_str_value()),
            "flatAmount": lambda n : setattr(self, 'flat_amount', n.get_float_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "unitAmount": lambda n : setattr(self, 'unit_amount', n.get_float_value()),
            "upTo": lambda n : setattr(self, 'up_to', n.get_str_value()),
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
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("currencyOptionId", self.currency_option_id)
        writer.write_float_value("flatAmount", self.flat_amount)
        writer.write_str_value("id", self.id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_float_value("unitAmount", self.unit_amount)
        writer.write_str_value("upTo", self.up_to)
        writer.write_str_value("updatedAt", self.updated_at)
    

