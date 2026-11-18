from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .create_subscription_portal_request_schema_features_subscription_cancel_when import CreateSubscriptionPortalRequestSchema_features_subscriptionCancel_when

@dataclass
class CreateSubscriptionPortalRequestSchema_features_subscriptionCancel(Parsable):
    """
    Enables a customer to cancel their subscription.
    """
    # Whether to enable this feature in the portal.
    enabled: Optional[bool] = None
    # `now` cancels the subscription immediately. `end` schedules cancellation at the end of the current billing period.
    when: Optional[CreateSubscriptionPortalRequestSchema_features_subscriptionCancel_when] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateSubscriptionPortalRequestSchema_features_subscriptionCancel:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateSubscriptionPortalRequestSchema_features_subscriptionCancel
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateSubscriptionPortalRequestSchema_features_subscriptionCancel()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .create_subscription_portal_request_schema_features_subscription_cancel_when import CreateSubscriptionPortalRequestSchema_features_subscriptionCancel_when

        from .create_subscription_portal_request_schema_features_subscription_cancel_when import CreateSubscriptionPortalRequestSchema_features_subscriptionCancel_when

        fields: dict[str, Callable[[Any], None]] = {
            "enabled": lambda n : setattr(self, 'enabled', n.get_bool_value()),
            "when": lambda n : setattr(self, 'when', n.get_enum_value(CreateSubscriptionPortalRequestSchema_features_subscriptionCancel_when)),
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
        writer.write_bool_value("enabled", self.enabled)
        writer.write_enum_value("when", self.when)
    

