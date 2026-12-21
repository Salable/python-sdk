from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .portal_customer_update import PortalCustomerUpdate
    from .portal_invoice_history import PortalInvoiceHistory
    from .portal_payment_method_update import PortalPaymentMethodUpdate
    from .portal_subscription_cancel import PortalSubscriptionCancel

@dataclass
class PortalFeatures(Parsable):
    # Enables a customer to update their personal information.
    customer_update: Optional[PortalCustomerUpdate] = None
    # Enables a customer to view their invoice history.
    invoice_history: Optional[PortalInvoiceHistory] = None
    # Enables a customer to update their payment card details.
    payment_method_update: Optional[PortalPaymentMethodUpdate] = None
    # Enables a customer to cancel their subscription.
    subscription_cancel: Optional[PortalSubscriptionCancel] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PortalFeatures:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PortalFeatures
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PortalFeatures()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .portal_customer_update import PortalCustomerUpdate
        from .portal_invoice_history import PortalInvoiceHistory
        from .portal_payment_method_update import PortalPaymentMethodUpdate
        from .portal_subscription_cancel import PortalSubscriptionCancel

        from .portal_customer_update import PortalCustomerUpdate
        from .portal_invoice_history import PortalInvoiceHistory
        from .portal_payment_method_update import PortalPaymentMethodUpdate
        from .portal_subscription_cancel import PortalSubscriptionCancel

        fields: dict[str, Callable[[Any], None]] = {
            "customerUpdate": lambda n : setattr(self, 'customer_update', n.get_object_value(PortalCustomerUpdate)),
            "invoiceHistory": lambda n : setattr(self, 'invoice_history', n.get_object_value(PortalInvoiceHistory)),
            "paymentMethodUpdate": lambda n : setattr(self, 'payment_method_update', n.get_object_value(PortalPaymentMethodUpdate)),
            "subscriptionCancel": lambda n : setattr(self, 'subscription_cancel', n.get_object_value(PortalSubscriptionCancel)),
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
    

