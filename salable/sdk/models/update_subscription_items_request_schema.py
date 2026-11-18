from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_subscription_items_request_schema_items import UpdateSubscriptionItemsRequestSchema_items
    from .update_subscription_items_request_schema_proration import UpdateSubscriptionItemsRequestSchema_proration

@dataclass
class UpdateSubscriptionItemsRequestSchema(Parsable):
    # The list of plan changes to apply to the subscription. Maximum of 100 items per request.
    items: Optional[list[UpdateSubscriptionItemsRequestSchema_items]] = None
    # Controls how Stripe handles proration when items change mid-billing-period. Required for paid subscriptions; not applicable to Salable-only subscriptions. One of `always_invoice`, `create_prorations`, `none`.
    proration: Optional[UpdateSubscriptionItemsRequestSchema_proration] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateSubscriptionItemsRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateSubscriptionItemsRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateSubscriptionItemsRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_subscription_items_request_schema_items import UpdateSubscriptionItemsRequestSchema_items
        from .update_subscription_items_request_schema_proration import UpdateSubscriptionItemsRequestSchema_proration

        from .update_subscription_items_request_schema_items import UpdateSubscriptionItemsRequestSchema_items
        from .update_subscription_items_request_schema_proration import UpdateSubscriptionItemsRequestSchema_proration

        fields: dict[str, Callable[[Any], None]] = {
            "items": lambda n : setattr(self, 'items', n.get_collection_of_object_values(UpdateSubscriptionItemsRequestSchema_items)),
            "proration": lambda n : setattr(self, 'proration', n.get_enum_value(UpdateSubscriptionItemsRequestSchema_proration)),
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
        writer.write_collection_of_object_values("items", self.items)
        writer.write_enum_value("proration", self.proration)
    

