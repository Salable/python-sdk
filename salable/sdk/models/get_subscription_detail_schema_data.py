from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_detail_schema_data_owner import GetSubscriptionDetailSchema_data_owner
    from .get_subscription_detail_schema_data_subscription_plans import GetSubscriptionDetailSchema_data_subscriptionPlans

@dataclass
class GetSubscriptionDetailSchema_data(Parsable):
    # The cancelAtPeriodEnd property
    cancel_at_period_end: Optional[bool] = None
    # The cancelledAt property
    cancelled_at: Optional[str] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The currencyShortCode property
    currency_short_code: Optional[str] = None
    # The customerId property
    customer_id: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The intervalCount property
    interval_count: Optional[int] = None
    # The isPerpetual property
    is_perpetual: Optional[bool] = None
    # The isSalableOnly property
    is_salable_only: Optional[bool] = None
    # The organisation property
    organisation: Optional[str] = None
    # The owner property
    owner: Optional[GetSubscriptionDetailSchema_data_owner] = None
    # The ownerId property
    owner_id: Optional[str] = None
    # The startDate property
    start_date: Optional[str] = None
    # The status property
    status: Optional[str] = None
    # The stripeSubscriptionId property
    stripe_subscription_id: Optional[str] = None
    # The subscriptionPlans property
    subscription_plans: Optional[GetSubscriptionDetailSchema_data_subscriptionPlans] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionDetailSchema_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionDetailSchema_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionDetailSchema_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_detail_schema_data_owner import GetSubscriptionDetailSchema_data_owner
        from .get_subscription_detail_schema_data_subscription_plans import GetSubscriptionDetailSchema_data_subscriptionPlans

        from .get_subscription_detail_schema_data_owner import GetSubscriptionDetailSchema_data_owner
        from .get_subscription_detail_schema_data_subscription_plans import GetSubscriptionDetailSchema_data_subscriptionPlans

        fields: dict[str, Callable[[Any], None]] = {
            "cancelAtPeriodEnd": lambda n : setattr(self, 'cancel_at_period_end', n.get_bool_value()),
            "cancelledAt": lambda n : setattr(self, 'cancelled_at', n.get_str_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "currencyShortCode": lambda n : setattr(self, 'currency_short_code', n.get_str_value()),
            "customerId": lambda n : setattr(self, 'customer_id', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "intervalCount": lambda n : setattr(self, 'interval_count', n.get_int_value()),
            "isPerpetual": lambda n : setattr(self, 'is_perpetual', n.get_bool_value()),
            "isSalableOnly": lambda n : setattr(self, 'is_salable_only', n.get_bool_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "owner": lambda n : setattr(self, 'owner', n.get_object_value(GetSubscriptionDetailSchema_data_owner)),
            "ownerId": lambda n : setattr(self, 'owner_id', n.get_str_value()),
            "startDate": lambda n : setattr(self, 'start_date', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_str_value()),
            "stripeSubscriptionId": lambda n : setattr(self, 'stripe_subscription_id', n.get_str_value()),
            "subscriptionPlans": lambda n : setattr(self, 'subscription_plans', n.get_object_value(GetSubscriptionDetailSchema_data_subscriptionPlans)),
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
        writer.write_bool_value("cancelAtPeriodEnd", self.cancel_at_period_end)
        writer.write_str_value("cancelledAt", self.cancelled_at)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("currencyShortCode", self.currency_short_code)
        writer.write_str_value("customerId", self.customer_id)
        writer.write_str_value("id", self.id)
        writer.write_int_value("intervalCount", self.interval_count)
        writer.write_bool_value("isPerpetual", self.is_perpetual)
        writer.write_bool_value("isSalableOnly", self.is_salable_only)
        writer.write_str_value("organisation", self.organisation)
        writer.write_object_value("owner", self.owner)
        writer.write_str_value("ownerId", self.owner_id)
        writer.write_str_value("startDate", self.start_date)
        writer.write_str_value("status", self.status)
        writer.write_str_value("stripeSubscriptionId", self.stripe_subscription_id)
        writer.write_object_value("subscriptionPlans", self.subscription_plans)
        writer.write_str_value("updatedAt", self.updated_at)
    

