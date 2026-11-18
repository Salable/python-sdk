from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_inactive_at import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_inactiveAt
    from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_records import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records
    from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_stripe_subscription_item_id import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemId

@dataclass
class SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The inactiveAt property
    inactive_at: Optional[SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_inactiveAt] = None
    # The meterSlug property
    meter_slug: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The ownerId property
    owner_id: Optional[str] = None
    # The records property
    records: Optional[SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records] = None
    # The stripeSubscriptionItemId property
    stripe_subscription_item_id: Optional[SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemId] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_inactive_at import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_inactiveAt
        from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_records import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records
        from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_stripe_subscription_item_id import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemId

        from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_inactive_at import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_inactiveAt
        from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_records import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records
        from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_stripe_subscription_item_id import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemId

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "inactiveAt": lambda n : setattr(self, 'inactive_at', n.get_object_value(SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_inactiveAt)),
            "meterSlug": lambda n : setattr(self, 'meter_slug', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "ownerId": lambda n : setattr(self, 'owner_id', n.get_str_value()),
            "records": lambda n : setattr(self, 'records', n.get_object_value(SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records)),
            "stripeSubscriptionItemId": lambda n : setattr(self, 'stripe_subscription_item_id', n.get_object_value(SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_stripeSubscriptionItemId)),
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
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_object_value("inactiveAt", self.inactive_at)
        writer.write_str_value("meterSlug", self.meter_slug)
        writer.write_str_value("organisation", self.organisation)
        writer.write_str_value("ownerId", self.owner_id)
        writer.write_object_value("records", self.records)
        writer.write_object_value("stripeSubscriptionItemId", self.stripe_subscription_item_id)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

