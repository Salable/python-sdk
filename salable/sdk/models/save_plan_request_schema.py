from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .save_plan_request_schema_line_items import SavePlanRequestSchema_lineItems

@dataclass
class SavePlanRequestSchema(Parsable):
    # The archivedAt property
    archived_at: Optional[datetime.datetime] = None
    # The entitlements property
    entitlements: Optional[list[str]] = None
    # The id property
    id: Optional[str] = None
    # The isActive property
    is_active: Optional[bool] = None
    # The isPerpetual property
    is_perpetual: Optional[bool] = None
    # The lineItems property
    line_items: Optional[list[SavePlanRequestSchema_lineItems]] = None
    # The name property
    name: Optional[str] = None
    # The productId property
    product_id: Optional[str] = None
    # The tierTag property
    tier_tag: Optional[str] = None
    # The trialPeriodDays property
    trial_period_days: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SavePlanRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SavePlanRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SavePlanRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .save_plan_request_schema_line_items import SavePlanRequestSchema_lineItems

        from .save_plan_request_schema_line_items import SavePlanRequestSchema_lineItems

        fields: dict[str, Callable[[Any], None]] = {
            "archivedAt": lambda n : setattr(self, 'archived_at', n.get_datetime_value()),
            "entitlements": lambda n : setattr(self, 'entitlements', n.get_collection_of_primitive_values(str)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isActive": lambda n : setattr(self, 'is_active', n.get_bool_value()),
            "isPerpetual": lambda n : setattr(self, 'is_perpetual', n.get_bool_value()),
            "lineItems": lambda n : setattr(self, 'line_items', n.get_collection_of_object_values(SavePlanRequestSchema_lineItems)),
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
        writer.write_datetime_value("archivedAt", self.archived_at)
        writer.write_collection_of_primitive_values("entitlements", self.entitlements)
        writer.write_str_value("id", self.id)
        writer.write_bool_value("isActive", self.is_active)
        writer.write_bool_value("isPerpetual", self.is_perpetual)
        writer.write_collection_of_object_values("lineItems", self.line_items)
        writer.write_str_value("name", self.name)
        writer.write_str_value("productId", self.product_id)
        writer.write_str_value("tierTag", self.tier_tag)
        writer.write_float_value("trialPeriodDays", self.trial_period_days)
    

