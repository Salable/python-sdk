from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_plan_detail_schema_data_entitlements import GetPlanDetailSchema_data_entitlements
    from .get_plan_detail_schema_data_line_items import GetPlanDetailSchema_data_lineItems
    from .get_plan_detail_schema_data_product import GetPlanDetailSchema_data_product
    from .get_plan_detail_schema_data_subscription_plans import GetPlanDetailSchema_data_subscriptionPlans
    from .get_plan_detail_schema_data_tier_tag import GetPlanDetailSchema_data_tierTag

@dataclass
class GetPlanDetailSchema_data(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The archivedAt property
    archived_at: Optional[str] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The entitlements property
    entitlements: Optional[GetPlanDetailSchema_data_entitlements] = None
    # The id property
    id: Optional[str] = None
    # The isActive property
    is_active: Optional[bool] = None
    # The isPerpetual property
    is_perpetual: Optional[bool] = None
    # The lineItems property
    line_items: Optional[GetPlanDetailSchema_data_lineItems] = None
    # The name property
    name: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The product property
    product: Optional[GetPlanDetailSchema_data_product] = None
    # The productId property
    product_id: Optional[str] = None
    # The subscriptionPlans property
    subscription_plans: Optional[GetPlanDetailSchema_data_subscriptionPlans] = None
    # The tierTag property
    tier_tag: Optional[GetPlanDetailSchema_data_tierTag] = None
    # The tierTagId property
    tier_tag_id: Optional[str] = None
    # The trialPeriodDays property
    trial_period_days: Optional[int] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetPlanDetailSchema_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetPlanDetailSchema_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetPlanDetailSchema_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_plan_detail_schema_data_entitlements import GetPlanDetailSchema_data_entitlements
        from .get_plan_detail_schema_data_line_items import GetPlanDetailSchema_data_lineItems
        from .get_plan_detail_schema_data_product import GetPlanDetailSchema_data_product
        from .get_plan_detail_schema_data_subscription_plans import GetPlanDetailSchema_data_subscriptionPlans
        from .get_plan_detail_schema_data_tier_tag import GetPlanDetailSchema_data_tierTag

        from .get_plan_detail_schema_data_entitlements import GetPlanDetailSchema_data_entitlements
        from .get_plan_detail_schema_data_line_items import GetPlanDetailSchema_data_lineItems
        from .get_plan_detail_schema_data_product import GetPlanDetailSchema_data_product
        from .get_plan_detail_schema_data_subscription_plans import GetPlanDetailSchema_data_subscriptionPlans
        from .get_plan_detail_schema_data_tier_tag import GetPlanDetailSchema_data_tierTag

        fields: dict[str, Callable[[Any], None]] = {
            "archivedAt": lambda n : setattr(self, 'archived_at', n.get_str_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "entitlements": lambda n : setattr(self, 'entitlements', n.get_object_value(GetPlanDetailSchema_data_entitlements)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isActive": lambda n : setattr(self, 'is_active', n.get_bool_value()),
            "isPerpetual": lambda n : setattr(self, 'is_perpetual', n.get_bool_value()),
            "lineItems": lambda n : setattr(self, 'line_items', n.get_object_value(GetPlanDetailSchema_data_lineItems)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "product": lambda n : setattr(self, 'product', n.get_object_value(GetPlanDetailSchema_data_product)),
            "productId": lambda n : setattr(self, 'product_id', n.get_str_value()),
            "subscriptionPlans": lambda n : setattr(self, 'subscription_plans', n.get_object_value(GetPlanDetailSchema_data_subscriptionPlans)),
            "tierTag": lambda n : setattr(self, 'tier_tag', n.get_object_value(GetPlanDetailSchema_data_tierTag)),
            "tierTagId": lambda n : setattr(self, 'tier_tag_id', n.get_str_value()),
            "trialPeriodDays": lambda n : setattr(self, 'trial_period_days', n.get_int_value()),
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
        writer.write_str_value("archivedAt", self.archived_at)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_object_value("entitlements", self.entitlements)
        writer.write_str_value("id", self.id)
        writer.write_bool_value("isActive", self.is_active)
        writer.write_bool_value("isPerpetual", self.is_perpetual)
        writer.write_object_value("lineItems", self.line_items)
        writer.write_str_value("name", self.name)
        writer.write_str_value("organisation", self.organisation)
        writer.write_object_value("product", self.product)
        writer.write_str_value("productId", self.product_id)
        writer.write_object_value("subscriptionPlans", self.subscription_plans)
        writer.write_object_value("tierTag", self.tier_tag)
        writer.write_str_value("tierTagId", self.tier_tag_id)
        writer.write_int_value("trialPeriodDays", self.trial_period_days)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

