from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_records_data import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data

@dataclass
class SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The data property
    data: Optional[list[SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data]] = None
    # The hasMore property
    has_more: Optional[bool] = None
    # The path property
    path: Optional[str] = None
    # The type property
    type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_records_data import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data

        from .subscription_plans_get_response_data_subscription_plan_line_items_data_usage_records_data import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data

        fields: dict[str, Callable[[Any], None]] = {
            "data": lambda n : setattr(self, 'data', n.get_collection_of_object_values(SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_usage_records_data)),
            "hasMore": lambda n : setattr(self, 'has_more', n.get_bool_value()),
            "path": lambda n : setattr(self, 'path', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_str_value()),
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
        writer.write_collection_of_object_values("data", self.data)
        writer.write_bool_value("hasMore", self.has_more)
        writer.write_str_value("path", self.path)
        writer.write_str_value("type", self.type)
        writer.write_additional_data_value(self.additional_data)
    

