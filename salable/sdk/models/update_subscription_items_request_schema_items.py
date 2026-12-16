from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_subscription_items_request_schema_add import UpdateSubscriptionItemsRequestSchemaAdd
    from .update_subscription_items_request_schema_remove import UpdateSubscriptionItemsRequestSchemaRemove
    from .update_subscription_items_request_schema_replace import UpdateSubscriptionItemsRequestSchemaReplace

@dataclass
class UpdateSubscriptionItemsRequestSchema_items(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes UpdateSubscriptionItemsRequestSchemaAdd, UpdateSubscriptionItemsRequestSchemaRemove, UpdateSubscriptionItemsRequestSchemaReplace
    """
    # Composed type representation for type UpdateSubscriptionItemsRequestSchemaAdd
    update_subscription_items_request_schema_add: Optional[UpdateSubscriptionItemsRequestSchemaAdd] = None
    # Composed type representation for type UpdateSubscriptionItemsRequestSchemaRemove
    update_subscription_items_request_schema_remove: Optional[UpdateSubscriptionItemsRequestSchemaRemove] = None
    # Composed type representation for type UpdateSubscriptionItemsRequestSchemaReplace
    update_subscription_items_request_schema_replace: Optional[UpdateSubscriptionItemsRequestSchemaReplace] = None
    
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
        from .update_subscription_items_request_schema_add import UpdateSubscriptionItemsRequestSchemaAdd

        result.update_subscription_items_request_schema_add = UpdateSubscriptionItemsRequestSchemaAdd()
        from .update_subscription_items_request_schema_remove import UpdateSubscriptionItemsRequestSchemaRemove

        result.update_subscription_items_request_schema_remove = UpdateSubscriptionItemsRequestSchemaRemove()
        from .update_subscription_items_request_schema_replace import UpdateSubscriptionItemsRequestSchemaReplace

        result.update_subscription_items_request_schema_replace = UpdateSubscriptionItemsRequestSchemaReplace()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_subscription_items_request_schema_add import UpdateSubscriptionItemsRequestSchemaAdd
        from .update_subscription_items_request_schema_remove import UpdateSubscriptionItemsRequestSchemaRemove
        from .update_subscription_items_request_schema_replace import UpdateSubscriptionItemsRequestSchemaReplace

        if self.update_subscription_items_request_schema_add or self.update_subscription_items_request_schema_remove or self.update_subscription_items_request_schema_replace:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.update_subscription_items_request_schema_add, self.update_subscription_items_request_schema_remove, self.update_subscription_items_request_schema_replace)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value(None, self.update_subscription_items_request_schema_add, self.update_subscription_items_request_schema_remove, self.update_subscription_items_request_schema_replace)
    

