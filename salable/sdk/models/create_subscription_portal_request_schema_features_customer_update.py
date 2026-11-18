from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .create_subscription_portal_request_schema_features_customer_update_allowed_updates import CreateSubscriptionPortalRequestSchema_features_customerUpdate_allowedUpdates

@dataclass
class CreateSubscriptionPortalRequestSchema_features_customerUpdate(Parsable):
    """
    Enables a customer to update their personal information.
    """
    # The customer fields that can be updated. Accepted values: `name`, `email`, `address`, `phone`, `shipping`.
    allowed_updates: Optional[list[CreateSubscriptionPortalRequestSchema_features_customerUpdate_allowedUpdates]] = None
    # Whether to enable this feature in the portal.
    enabled: Optional[bool] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateSubscriptionPortalRequestSchema_features_customerUpdate:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateSubscriptionPortalRequestSchema_features_customerUpdate
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateSubscriptionPortalRequestSchema_features_customerUpdate()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .create_subscription_portal_request_schema_features_customer_update_allowed_updates import CreateSubscriptionPortalRequestSchema_features_customerUpdate_allowedUpdates

        from .create_subscription_portal_request_schema_features_customer_update_allowed_updates import CreateSubscriptionPortalRequestSchema_features_customerUpdate_allowedUpdates

        fields: dict[str, Callable[[Any], None]] = {
            "allowedUpdates": lambda n : setattr(self, 'allowed_updates', n.get_collection_of_enum_values(CreateSubscriptionPortalRequestSchema_features_customerUpdate_allowedUpdates)),
            "enabled": lambda n : setattr(self, 'enabled', n.get_bool_value()),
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
        writer.write_collection_of_enum_values("allowedUpdates", self.allowed_updates)
        writer.write_bool_value("enabled", self.enabled)
    

