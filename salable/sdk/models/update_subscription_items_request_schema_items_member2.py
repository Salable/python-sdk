from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_subscription_items_request_schema_items_member2_metadata import UpdateSubscriptionItemsRequestSchema_itemsMember2_metadata

@dataclass
class UpdateSubscriptionItemsRequestSchema_itemsMember2(Parsable):
    # Add a new plan to the subscription.
    action: Optional[str] = None
    # Your internal identifier for the entity that will receive access to the added plan. When omitted, an empty group is created.
    grantee: Optional[str] = None
    # Per-line-item quantity overrides, keyed by line item slug. (Deprecated: line item IDs are also accepted for existing integrations; new integrations should use slugs.)
    metadata: Optional[UpdateSubscriptionItemsRequestSchema_itemsMember2_metadata] = None
    # The ID of the plan to act on.
    plan_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateSubscriptionItemsRequestSchema_itemsMember2:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateSubscriptionItemsRequestSchema_itemsMember2
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateSubscriptionItemsRequestSchema_itemsMember2()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_subscription_items_request_schema_items_member2_metadata import UpdateSubscriptionItemsRequestSchema_itemsMember2_metadata

        from .update_subscription_items_request_schema_items_member2_metadata import UpdateSubscriptionItemsRequestSchema_itemsMember2_metadata

        fields: dict[str, Callable[[Any], None]] = {
            "action": lambda n : setattr(self, 'action', n.get_str_value()),
            "grantee": lambda n : setattr(self, 'grantee', n.get_str_value()),
            "metadata": lambda n : setattr(self, 'metadata', n.get_object_value(UpdateSubscriptionItemsRequestSchema_itemsMember2_metadata)),
            "planId": lambda n : setattr(self, 'plan_id', n.get_str_value()),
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
        writer.write_str_value("action", self.action)
        writer.write_str_value("grantee", self.grantee)
        writer.write_object_value("metadata", self.metadata)
        writer.write_str_value("planId", self.plan_id)
    

