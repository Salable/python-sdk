from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_detail_schema_data_subscription_plans_data_plan_trial_period_days_member1 import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDaysMember1

@dataclass
class GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDays(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDaysMember1, int
    """
    # Composed type representation for type GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDaysMember1
    get_subscription_detail_schema_data_subscription_plans_data_plan_trial_period_days_member1: Optional[GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDaysMember1] = None
    # Composed type representation for type int
    integer: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDays:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDays
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDays()
        if integer_value := parse_node.get_int_value():
            result.integer = integer_value
        else:
            from .get_subscription_detail_schema_data_subscription_plans_data_plan_trial_period_days_member1 import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDaysMember1

            result.get_subscription_detail_schema_data_subscription_plans_data_plan_trial_period_days_member1 = GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDaysMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_trial_period_days_member1 import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDaysMember1

        if self.get_subscription_detail_schema_data_subscription_plans_data_plan_trial_period_days_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.get_subscription_detail_schema_data_subscription_plans_data_plan_trial_period_days_member1)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        if self.integer:
            writer.write_int_value(None, self.integer)
        else:
            writer.write_object_value(None, self.get_subscription_detail_schema_data_subscription_plans_data_plan_trial_period_days_member1)
    

