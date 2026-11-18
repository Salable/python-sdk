from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_subscription_items_request_schema_items_member1 import UpdateSubscriptionItemsRequestSchema_itemsMember1
    from .update_subscription_items_request_schema_items_member2 import UpdateSubscriptionItemsRequestSchema_itemsMember2
    from .update_subscription_items_request_schema_items_member3 import UpdateSubscriptionItemsRequestSchema_itemsMember3

@dataclass
class UpdateSubscriptionItemsRequestSchema_items(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes UpdateSubscriptionItemsRequestSchema_itemsMember1, UpdateSubscriptionItemsRequestSchema_itemsMember2, UpdateSubscriptionItemsRequestSchema_itemsMember3
    """
    # Composed type representation for type UpdateSubscriptionItemsRequestSchema_itemsMember1
    update_subscription_items_request_schema_items_member1: Optional[UpdateSubscriptionItemsRequestSchema_itemsMember1] = None
    # Composed type representation for type UpdateSubscriptionItemsRequestSchema_itemsMember2
    update_subscription_items_request_schema_items_member2: Optional[UpdateSubscriptionItemsRequestSchema_itemsMember2] = None
    # Composed type representation for type UpdateSubscriptionItemsRequestSchema_itemsMember3
    update_subscription_items_request_schema_items_member3: Optional[UpdateSubscriptionItemsRequestSchema_itemsMember3] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateSubscriptionItemsRequestSchema_items:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateSubscriptionItemsRequestSchema_items
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = UpdateSubscriptionItemsRequestSchema_items()
        from .update_subscription_items_request_schema_items_member1 import UpdateSubscriptionItemsRequestSchema_itemsMember1

        result.update_subscription_items_request_schema_items_member1 = UpdateSubscriptionItemsRequestSchema_itemsMember1()
        from .update_subscription_items_request_schema_items_member2 import UpdateSubscriptionItemsRequestSchema_itemsMember2

        result.update_subscription_items_request_schema_items_member2 = UpdateSubscriptionItemsRequestSchema_itemsMember2()
        from .update_subscription_items_request_schema_items_member3 import UpdateSubscriptionItemsRequestSchema_itemsMember3

        result.update_subscription_items_request_schema_items_member3 = UpdateSubscriptionItemsRequestSchema_itemsMember3()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_subscription_items_request_schema_items_member1 import UpdateSubscriptionItemsRequestSchema_itemsMember1
        from .update_subscription_items_request_schema_items_member2 import UpdateSubscriptionItemsRequestSchema_itemsMember2
        from .update_subscription_items_request_schema_items_member3 import UpdateSubscriptionItemsRequestSchema_itemsMember3

        if self.update_subscription_items_request_schema_items_member1 or self.update_subscription_items_request_schema_items_member2 or self.update_subscription_items_request_schema_items_member3:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.update_subscription_items_request_schema_items_member1, self.update_subscription_items_request_schema_items_member2, self.update_subscription_items_request_schema_items_member3)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value(None, self.update_subscription_items_request_schema_items_member1, self.update_subscription_items_request_schema_items_member2, self.update_subscription_items_request_schema_items_member3)
    

