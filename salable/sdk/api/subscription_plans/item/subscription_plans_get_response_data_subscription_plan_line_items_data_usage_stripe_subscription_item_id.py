from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_stripe_subscription_item_id_member1 import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemIdMember1

@dataclass
class SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemId(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes str, SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemIdMember1
    """
    # Composed type representation for type str
    string: Optional[str] = None
    # Composed type representation for type SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemIdMember1
    subscription_plans_get_response_data_subscription_plan_line_items_data_usage_stripe_subscription_item_id_member1: Optional[SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemIdMember1] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemId:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemId
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemId()
        if string_value := parse_node.get_str_value():
            result.string = string_value
        else:
            from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_stripe_subscription_item_id_member1 import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemIdMember1

            result.subscription_plans_get_response_data_subscription_plan_line_items_data_usage_stripe_subscription_item_id_member1 = SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemIdMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_stripe_subscription_item_id_member1 import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemIdMember1

        if self.subscription_plans_get_response_data_subscription_plan_line_items_data_usage_stripe_subscription_item_id_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.subscription_plans_get_response_data_subscription_plan_line_items_data_usage_stripe_subscription_item_id_member1)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        if self.string:
            writer.write_str_value(None, self.string)
        else:
            writer.write_object_value(None, self.subscription_plans_get_response_data_subscription_plan_line_items_data_usage_stripe_subscription_item_id_member1)
    

