from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .create_subscription_portal_request_schema_features_customer_update import CreateSubscriptionPortalRequestSchema_features_customerUpdate
    from .create_subscription_portal_request_schema_features_invoice_history import CreateSubscriptionPortalRequestSchema_features_invoiceHistory
    from .create_subscription_portal_request_schema_features_payment_method_update import CreateSubscriptionPortalRequestSchema_features_paymentMethodUpdate
    from .create_subscription_portal_request_schema_features_subscription_cancel import CreateSubscriptionPortalRequestSchema_features_subscriptionCancel

@dataclass
class CreateSubscriptionPortalRequestSchema_features(Parsable):
    """
    The portal features to enable for this session.
    """
    # Enables a customer to update their personal information.
    customer_update: Optional[CreateSubscriptionPortalRequestSchema_features_customerUpdate] = None
    # Enables a customer to view their invoice history.
    invoice_history: Optional[CreateSubscriptionPortalRequestSchema_features_invoiceHistory] = None
    # Enables a customer to update their payment card details.
    payment_method_update: Optional[CreateSubscriptionPortalRequestSchema_features_paymentMethodUpdate] = None
    # Enables a customer to cancel their subscription.
    subscription_cancel: Optional[CreateSubscriptionPortalRequestSchema_features_subscriptionCancel] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateSubscriptionPortalRequestSchema_features:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateSubscriptionPortalRequestSchema_features
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateSubscriptionPortalRequestSchema_features()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .create_subscription_portal_request_schema_features_customer_update import CreateSubscriptionPortalRequestSchema_features_customerUpdate
        from .create_subscription_portal_request_schema_features_invoice_history import CreateSubscriptionPortalRequestSchema_features_invoiceHistory
        from .create_subscription_portal_request_schema_features_payment_method_update import CreateSubscriptionPortalRequestSchema_features_paymentMethodUpdate
        from .create_subscription_portal_request_schema_features_subscription_cancel import CreateSubscriptionPortalRequestSchema_features_subscriptionCancel

        from .create_subscription_portal_request_schema_features_customer_update import CreateSubscriptionPortalRequestSchema_features_customerUpdate
        from .create_subscription_portal_request_schema_features_invoice_history import CreateSubscriptionPortalRequestSchema_features_invoiceHistory
        from .create_subscription_portal_request_schema_features_payment_method_update import CreateSubscriptionPortalRequestSchema_features_paymentMethodUpdate
        from .create_subscription_portal_request_schema_features_subscription_cancel import CreateSubscriptionPortalRequestSchema_features_subscriptionCancel

        fields: dict[str, Callable[[Any], None]] = {
            "customerUpdate": lambda n : setattr(self, 'customer_update', n.get_object_value(CreateSubscriptionPortalRequestSchema_features_customerUpdate)),
            "invoiceHistory": lambda n : setattr(self, 'invoice_history', n.get_object_value(CreateSubscriptionPortalRequestSchema_features_invoiceHistory)),
            "paymentMethodUpdate": lambda n : setattr(self, 'payment_method_update', n.get_object_value(CreateSubscriptionPortalRequestSchema_features_paymentMethodUpdate)),
            "subscriptionCancel": lambda n : setattr(self, 'subscription_cancel', n.get_object_value(CreateSubscriptionPortalRequestSchema_features_subscriptionCancel)),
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
        writer.write_object_value("customerUpdate", self.customer_update)
        writer.write_object_value("invoiceHistory", self.invoice_history)
        writer.write_object_value("paymentMethodUpdate", self.payment_method_update)
        writer.write_object_value("subscriptionCancel", self.subscription_cancel)
    

