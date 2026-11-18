from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_plan_line_item_schema_data_line_item import GetSubscriptionPlanLineItemSchema_data_lineItem
    from .get_subscription_plan_line_item_schema_data_subscription_plan import GetSubscriptionPlanLineItemSchema_data_subscriptionPlan

@dataclass
class GetSubscriptionPlanLineItemSchema_data(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The createdAt property
    created_at: Optional[str] = None
    # The expiryDate property
    expiry_date: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The lineItem property
    line_item: Optional[GetSubscriptionPlanLineItemSchema_data_lineItem] = None
    # The lineItemStripeProductId property
    line_item_stripe_product_id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The quantity property
    quantity: Optional[int] = None
    # The stripePriceId property
    stripe_price_id: Optional[str] = None
    # The stripeSubscriptionItemId property
    stripe_subscription_item_id: Optional[str] = None
    # The subscriptionPlan property
    subscription_plan: Optional[GetSubscriptionPlanLineItemSchema_data_subscriptionPlan] = None
    # The subscriptionPlanId property
    subscription_plan_id: Optional[str] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    # The usageId property
    usage_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionPlanLineItemSchema_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionPlanLineItemSchema_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionPlanLineItemSchema_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_plan_line_item_schema_data_line_item import GetSubscriptionPlanLineItemSchema_data_lineItem
        from .get_subscription_plan_line_item_schema_data_subscription_plan import GetSubscriptionPlanLineItemSchema_data_subscriptionPlan

        from .get_subscription_plan_line_item_schema_data_line_item import GetSubscriptionPlanLineItemSchema_data_lineItem
        from .get_subscription_plan_line_item_schema_data_subscription_plan import GetSubscriptionPlanLineItemSchema_data_subscriptionPlan

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "expiryDate": lambda n : setattr(self, 'expiry_date', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "lineItem": lambda n : setattr(self, 'line_item', n.get_object_value(GetSubscriptionPlanLineItemSchema_data_lineItem)),
            "lineItemStripeProductId": lambda n : setattr(self, 'line_item_stripe_product_id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "quantity": lambda n : setattr(self, 'quantity', n.get_int_value()),
            "stripePriceId": lambda n : setattr(self, 'stripe_price_id', n.get_str_value()),
            "stripeSubscriptionItemId": lambda n : setattr(self, 'stripe_subscription_item_id', n.get_str_value()),
            "subscriptionPlan": lambda n : setattr(self, 'subscription_plan', n.get_object_value(GetSubscriptionPlanLineItemSchema_data_subscriptionPlan)),
            "subscriptionPlanId": lambda n : setattr(self, 'subscription_plan_id', n.get_str_value()),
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
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("expiryDate", self.expiry_date)
        writer.write_str_value("id", self.id)
        writer.write_object_value("lineItem", self.line_item)
        writer.write_str_value("lineItemStripeProductId", self.line_item_stripe_product_id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_int_value("quantity", self.quantity)
        writer.write_str_value("stripePriceId", self.stripe_price_id)
        writer.write_str_value("stripeSubscriptionItemId", self.stripe_subscription_item_id)
        writer.write_object_value("subscriptionPlan", self.subscription_plan)
        writer.write_str_value("subscriptionPlanId", self.subscription_plan_id)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_str_value("usageId", self.usage_id)
        writer.write_additional_data_value(self.additional_data)
    

