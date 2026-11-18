from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_plan_detail_schema_data_subscription_plans_data_subscription_owner_stripe_customer_id_member1 import GetPlanDetailSchema_data_subscriptionPlans_data_subscription_owner_stripeCustomerIdMember1

@dataclass
class GetPlanDetailSchema_data_subscriptionPlans_data_subscription_owner_stripeCustomerId(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes GetPlanDetailSchema_data_subscriptionPlans_data_subscription_owner_stripeCustomerIdMember1, str
    """
    # Composed type representation for type GetPlanDetailSchema_data_subscriptionPlans_data_subscription_owner_stripeCustomerIdMember1
    get_plan_detail_schema_data_subscription_plans_data_subscription_owner_stripe_customer_id_member1: Optional[GetPlanDetailSchema_data_subscriptionPlans_data_subscription_owner_stripeCustomerIdMember1] = None
    # Composed type representation for type str
    string: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetPlanDetailSchema_data_subscriptionPlans_data_subscription_owner_stripeCustomerId:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetPlanDetailSchema_data_subscriptionPlans_data_subscription_owner_stripeCustomerId
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = GetPlanDetailSchema_data_subscriptionPlans_data_subscription_owner_stripeCustomerId()
        if string_value := parse_node.get_str_value():
            result.string = string_value
        else:
            from .get_plan_detail_schema_data_subscription_plans_data_subscription_owner_stripe_customer_id_member1 import GetPlanDetailSchema_data_subscriptionPlans_data_subscription_owner_stripeCustomerIdMember1

            result.get_plan_detail_schema_data_subscription_plans_data_subscription_owner_stripe_customer_id_member1 = GetPlanDetailSchema_data_subscriptionPlans_data_subscription_owner_stripeCustomerIdMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_plan_detail_schema_data_subscription_plans_data_subscription_owner_stripe_customer_id_member1 import GetPlanDetailSchema_data_subscriptionPlans_data_subscription_owner_stripeCustomerIdMember1

        if self.get_plan_detail_schema_data_subscription_plans_data_subscription_owner_stripe_customer_id_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.get_plan_detail_schema_data_subscription_plans_data_subscription_owner_stripe_customer_id_member1)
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
            writer.write_object_value(None, self.get_plan_detail_schema_data_subscription_plans_data_subscription_owner_stripe_customer_id_member1)
    

