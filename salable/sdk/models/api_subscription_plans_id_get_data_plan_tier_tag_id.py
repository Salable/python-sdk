from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .api_subscription_plans_id_get_data_plan_tier_tag_id_member1 import ApiSubscriptionPlansIdGetDataPlan_tierTagIdMember1

@dataclass
class ApiSubscriptionPlansIdGetDataPlan_tierTagId(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes ApiSubscriptionPlansIdGetDataPlan_tierTagIdMember1, str
    """
    # Composed type representation for type ApiSubscriptionPlansIdGetDataPlan_tierTagIdMember1
    api_subscription_plans_id_get_data_plan_tier_tag_id_member1: Optional[ApiSubscriptionPlansIdGetDataPlan_tierTagIdMember1] = None
    # Composed type representation for type str
    string: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ApiSubscriptionPlansIdGetDataPlan_tierTagId:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ApiSubscriptionPlansIdGetDataPlan_tierTagId
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = ApiSubscriptionPlansIdGetDataPlan_tierTagId()
        if string_value := parse_node.get_str_value():
            result.string = string_value
        else:
            from .api_subscription_plans_id_get_data_plan_tier_tag_id_member1 import ApiSubscriptionPlansIdGetDataPlan_tierTagIdMember1

            result.api_subscription_plans_id_get_data_plan_tier_tag_id_member1 = ApiSubscriptionPlansIdGetDataPlan_tierTagIdMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .api_subscription_plans_id_get_data_plan_tier_tag_id_member1 import ApiSubscriptionPlansIdGetDataPlan_tierTagIdMember1

        if self.api_subscription_plans_id_get_data_plan_tier_tag_id_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.api_subscription_plans_id_get_data_plan_tier_tag_id_member1)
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
            writer.write_object_value(None, self.api_subscription_plans_id_get_data_plan_tier_tag_id_member1)
    

