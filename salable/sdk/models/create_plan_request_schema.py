from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class CreatePlanRequestSchema(Parsable):
    # The isActive property
    is_active: Optional[bool] = None
    # The isPerpetual property
    is_perpetual: Optional[bool] = None
    # The name property
    name: Optional[str] = None
    # The productId property
    product_id: Optional[str] = None
    # The tierTag property
    tier_tag: Optional[str] = None
    # The trialPeriodDays property
    trial_period_days: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreatePlanRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreatePlanRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreatePlanRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "isActive": lambda n : setattr(self, 'is_active', n.get_bool_value()),
            "isPerpetual": lambda n : setattr(self, 'is_perpetual', n.get_bool_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "productId": lambda n : setattr(self, 'product_id', n.get_str_value()),
            "tierTag": lambda n : setattr(self, 'tier_tag', n.get_str_value()),
            "trialPeriodDays": lambda n : setattr(self, 'trial_period_days', n.get_float_value()),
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
        writer.write_bool_value("isPerpetual", self.is_perpetual)
        writer.write_str_value("name", self.name)
        writer.write_str_value("productId", self.product_id)
        writer.write_str_value("tierTag", self.tier_tag)
        writer.write_float_value("trialPeriodDays", self.trial_period_days)
    

