from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .subscription_plans_get_response_data_group import SubscriptionPlansGetResponse_data_group
    from .subscription_plans_get_response_data_owner import SubscriptionPlansGetResponse_data_owner
    from .subscription_plans_get_response_data_plan import SubscriptionPlansGetResponse_data_plan
    from .subscription_plans_get_response_data_subscription import SubscriptionPlansGetResponse_data_subscription
    from .subscription_plans_get_response_data_subscription_plan_line_items import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems

@dataclass
class SubscriptionPlansGetResponse_data(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The createdAt property
    created_at: Optional[str] = None
    # The expiryDate property
    expiry_date: Optional[str] = None
    # The group property
    group: Optional[SubscriptionPlansGetResponse_data_group] = None
    # The groupId property
    group_id: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The owner property
    owner: Optional[SubscriptionPlansGetResponse_data_owner] = None
    # The ownerId property
    owner_id: Optional[str] = None
    # The plan property
    plan: Optional[SubscriptionPlansGetResponse_data_plan] = None
    # The planId property
    plan_id: Optional[str] = None
    # The seats property
    seats: Optional[int] = None
    # The subscription property
    subscription: Optional[SubscriptionPlansGetResponse_data_subscription] = None
    # The subscriptionId property
    subscription_id: Optional[str] = None
    # The subscriptionPlanLineItems property
    subscription_plan_line_items: Optional[SubscriptionPlansGetResponse_data_subscriptionPlanLineItems] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubscriptionPlansGetResponse_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubscriptionPlansGetResponse_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubscriptionPlansGetResponse_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .subscription_plans_get_response_data_group import SubscriptionPlansGetResponse_data_group
        from .subscription_plans_get_response_data_owner import SubscriptionPlansGetResponse_data_owner
        from .subscription_plans_get_response_data_plan import SubscriptionPlansGetResponse_data_plan
        from .subscription_plans_get_response_data_subscription import SubscriptionPlansGetResponse_data_subscription
        from .subscription_plans_get_response_data_subscription_plan_line_items import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems

        from .subscription_plans_get_response_data_group import SubscriptionPlansGetResponse_data_group
        from .subscription_plans_get_response_data_owner import SubscriptionPlansGetResponse_data_owner
        from .subscription_plans_get_response_data_plan import SubscriptionPlansGetResponse_data_plan
        from .subscription_plans_get_response_data_subscription import SubscriptionPlansGetResponse_data_subscription
        from .subscription_plans_get_response_data_subscription_plan_line_items import SubscriptionPlansGetResponse_data_subscriptionPlanLineItems

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "expiryDate": lambda n : setattr(self, 'expiry_date', n.get_str_value()),
            "group": lambda n : setattr(self, 'group', n.get_object_value(SubscriptionPlansGetResponse_data_group)),
            "groupId": lambda n : setattr(self, 'group_id', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "owner": lambda n : setattr(self, 'owner', n.get_object_value(SubscriptionPlansGetResponse_data_owner)),
            "ownerId": lambda n : setattr(self, 'owner_id', n.get_str_value()),
            "plan": lambda n : setattr(self, 'plan', n.get_object_value(SubscriptionPlansGetResponse_data_plan)),
            "planId": lambda n : setattr(self, 'plan_id', n.get_str_value()),
            "seats": lambda n : setattr(self, 'seats', n.get_int_value()),
            "subscription": lambda n : setattr(self, 'subscription', n.get_object_value(SubscriptionPlansGetResponse_data_subscription)),
            "subscriptionId": lambda n : setattr(self, 'subscription_id', n.get_str_value()),
            "subscriptionPlanLineItems": lambda n : setattr(self, 'subscription_plan_line_items', n.get_object_value(SubscriptionPlansGetResponse_data_subscriptionPlanLineItems)),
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
        writer.write_str_value("expiryDate", self.expiry_date)
        writer.write_object_value("group", self.group)
        writer.write_str_value("groupId", self.group_id)
        writer.write_str_value("id", self.id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_object_value("owner", self.owner)
        writer.write_str_value("ownerId", self.owner_id)
        writer.write_object_value("plan", self.plan)
        writer.write_str_value("planId", self.plan_id)
        writer.write_int_value("seats", self.seats)
        writer.write_object_value("subscription", self.subscription)
        writer.write_str_value("subscriptionId", self.subscription_id)
        writer.write_object_value("subscriptionPlanLineItems", self.subscription_plan_line_items)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

