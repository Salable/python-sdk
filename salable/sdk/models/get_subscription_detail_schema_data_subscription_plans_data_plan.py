from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_detail_schema_data_subscription_plans_data_plan_archived_at import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_archivedAt
    from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTag
    from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_id import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagId
    from .get_subscription_detail_schema_data_subscription_plans_data_plan_trial_period_days import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDays

@dataclass
class GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The archivedAt property
    archived_at: Optional[GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_archivedAt] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The isActive property
    is_active: Optional[bool] = None
    # The isPerpetual property
    is_perpetual: Optional[bool] = None
    # The name property
    name: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The productId property
    product_id: Optional[str] = None
    # The tierTag property
    tier_tag: Optional[GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTag] = None
    # The tierTagId property
    tier_tag_id: Optional[GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagId] = None
    # The trialPeriodDays property
    trial_period_days: Optional[GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDays] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_archived_at import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_archivedAt
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTag
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_id import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagId
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_trial_period_days import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDays

        from .get_subscription_detail_schema_data_subscription_plans_data_plan_archived_at import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_archivedAt
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTag
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_tier_tag_id import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagId
        from .get_subscription_detail_schema_data_subscription_plans_data_plan_trial_period_days import GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDays

        fields: dict[str, Callable[[Any], None]] = {
            "archivedAt": lambda n : setattr(self, 'archived_at', n.get_object_value(GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_archivedAt)),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isActive": lambda n : setattr(self, 'is_active', n.get_bool_value()),
            "isPerpetual": lambda n : setattr(self, 'is_perpetual', n.get_bool_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "productId": lambda n : setattr(self, 'product_id', n.get_str_value()),
            "tierTag": lambda n : setattr(self, 'tier_tag', n.get_object_value(GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTag)),
            "tierTagId": lambda n : setattr(self, 'tier_tag_id', n.get_object_value(GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_tierTagId)),
            "trialPeriodDays": lambda n : setattr(self, 'trial_period_days', n.get_object_value(GetSubscriptionDetailSchema_data_subscriptionPlans_data_plan_trialPeriodDays)),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_str_value()),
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
        writer.write_object_value("archivedAt", self.archived_at)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_bool_value("isActive", self.is_active)
        writer.write_bool_value("isPerpetual", self.is_perpetual)
        writer.write_str_value("name", self.name)
        writer.write_str_value("organisation", self.organisation)
        writer.write_str_value("productId", self.product_id)
        writer.write_object_value("tierTag", self.tier_tag)
        writer.write_object_value("tierTagId", self.tier_tag_id)
        writer.write_object_value("trialPeriodDays", self.trial_period_days)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

