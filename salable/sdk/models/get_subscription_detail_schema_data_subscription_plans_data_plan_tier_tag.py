from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member1 import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember1
    from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member2 import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember2

@dataclass
class GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTag(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember1, GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember2
    """
    # Composed type representation for type GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember1
    get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member1: Optional[GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember1] = None
    # Composed type representation for type GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember2
    get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member2: Optional[GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember2] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTag:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTag
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTag()
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member1 import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember1

        result.get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member1 = GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember1()
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member2 import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember2

        result.get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member2 = GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember2()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member1 import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember1
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member2 import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagMember2

        if self.get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member1 or self.get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member2:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member1, self.get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member2)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value(None, self.get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member1, self.get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_member2)
    

