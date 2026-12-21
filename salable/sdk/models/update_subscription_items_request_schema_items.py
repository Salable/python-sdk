from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .subscription_item_add import SubscriptionItemAdd
    from .subscription_item_remove import SubscriptionItemRemove
    from .subscription_item_replace import SubscriptionItemReplace

@dataclass
class UpdateSubscriptionItemsRequestSchema_items(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes SubscriptionItemAdd, SubscriptionItemRemove, SubscriptionItemReplace
    """
    # Composed type representation for type SubscriptionItemAdd
    subscription_item_add: Optional[SubscriptionItemAdd] = None
    # Composed type representation for type SubscriptionItemRemove
    subscription_item_remove: Optional[SubscriptionItemRemove] = None
    # Composed type representation for type SubscriptionItemReplace
    subscription_item_replace: Optional[SubscriptionItemReplace] = None
    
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
        from .subscription_item_add import SubscriptionItemAdd

        result.subscription_item_add = SubscriptionItemAdd()
        from .subscription_item_remove import SubscriptionItemRemove

        result.subscription_item_remove = SubscriptionItemRemove()
        from .subscription_item_replace import SubscriptionItemReplace

        result.subscription_item_replace = SubscriptionItemReplace()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .subscription_item_add import SubscriptionItemAdd
        from .subscription_item_remove import SubscriptionItemRemove
        from .subscription_item_replace import SubscriptionItemReplace

        if self.subscription_item_add or self.subscription_item_remove or self.subscription_item_replace:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.subscription_item_add, self.subscription_item_remove, self.subscription_item_replace)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value(None, self.subscription_item_add, self.subscription_item_remove, self.subscription_item_replace)
    

