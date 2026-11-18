from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_records_data_recorded_at import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data_recordedAt

@dataclass
class SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data(Parsable):
    # The count property
    count: Optional[int] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The ownerId property
    owner_id: Optional[str] = None
    # The recordedAt property
    recorded_at: Optional[SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data_recordedAt] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    # The usageId property
    usage_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_records_data_recorded_at import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data_recordedAt

        from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_records_data_recorded_at import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data_recordedAt

        fields: dict[str, Callable[[Any], None]] = {
            "count": lambda n : setattr(self, 'count', n.get_int_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "ownerId": lambda n : setattr(self, 'owner_id', n.get_str_value()),
            "recordedAt": lambda n : setattr(self, 'recorded_at', n.get_object_value(SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data_recordedAt)),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_str_value()),
            "usageId": lambda n : setattr(self, 'usage_id', n.get_str_value()),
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
        writer.write_int_value("count", self.count)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_str_value("ownerId", self.owner_id)
        writer.write_object_value("recordedAt", self.recorded_at)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_str_value("usageId", self.usage_id)
    

