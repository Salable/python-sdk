from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_subscription_plan_line_item_schema_proration import UpdateSubscriptionPlanLineItemSchema_proration

@dataclass
class UpdateSubscriptionPlanLineItemSchema(Parsable):
    # Controls how Stripe handles proration when the quantity changes mid-billing-period. One of `always_invoice`, `create_prorations`, `none`.
    proration: Optional[UpdateSubscriptionPlanLineItemSchema_proration] = None
    # The new quantity for this subscription plan line item. Must be within the line item's minimum and maximum allowed quantities, and cannot be less than the number of current grantees on the attached group.
    quantity: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateSubscriptionPlanLineItemSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateSubscriptionPlanLineItemSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateSubscriptionPlanLineItemSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_subscription_plan_line_item_schema_proration import UpdateSubscriptionPlanLineItemSchema_proration

        from .update_subscription_plan_line_item_schema_proration import UpdateSubscriptionPlanLineItemSchema_proration

        fields: dict[str, Callable[[Any], None]] = {
            "proration": lambda n : setattr(self, 'proration', n.get_enum_value(UpdateSubscriptionPlanLineItemSchema_proration)),
            "quantity": lambda n : setattr(self, 'quantity', n.get_float_value()),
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
        writer.write_enum_value("proration", self.proration)
        writer.write_float_value("quantity", self.quantity)
    

