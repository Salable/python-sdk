from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .batch_subscription_actions_request_schema_action import BatchSubscriptionActionsRequestSchema_action

@dataclass
class BatchSubscriptionActionsRequestSchema(Parsable):
    # For cancel actions, whether Stripe should create prorated refunds for the subscriptions. Not applicable for Salable Only and Perpetual Subscriptions.
    prorate: Optional[bool] = True
    # The action to perform on all provided subscriptions. One of `cancel`, `enable-auto-renew`, `disable-auto-renew`, `delete`. The `delete` action is only available in test mode.
    action: Optional[BatchSubscriptionActionsRequestSchema_action] = None
    # The IDs of the subscriptions to apply the action to. Maximum of 500 IDs per request.
    subscription_ids: Optional[list[str]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BatchSubscriptionActionsRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BatchSubscriptionActionsRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BatchSubscriptionActionsRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .batch_subscription_actions_request_schema_action import BatchSubscriptionActionsRequestSchema_action

        from .batch_subscription_actions_request_schema_action import BatchSubscriptionActionsRequestSchema_action

        fields: dict[str, Callable[[Any], None]] = {
            "action": lambda n : setattr(self, 'action', n.get_enum_value(BatchSubscriptionActionsRequestSchema_action)),
            "prorate": lambda n : setattr(self, 'prorate', n.get_bool_value()),
            "subscriptionIds": lambda n : setattr(self, 'subscription_ids', n.get_collection_of_primitive_values(str)),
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
        writer.write_enum_value("action", self.action)
        writer.write_bool_value("prorate", self.prorate)
        writer.write_collection_of_primitive_values("subscriptionIds", self.subscription_ids)
    

