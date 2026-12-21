from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .owner_portal_customer_update import OwnerPortalCustomerUpdate
    from .owner_portal_invoice_history import OwnerPortalInvoiceHistory
    from .owner_portal_payment_method_update import OwnerPortalPaymentMethodUpdate
    from .owner_portal_subscription_cancel import OwnerPortalSubscriptionCancel

@dataclass
class OwnerPortalFeatures(Parsable):
    # Enables a customer to update their personal information.
    customer_update: Optional[OwnerPortalCustomerUpdate] = None
    # Enables a customer to view their invoice history.
    invoice_history: Optional[OwnerPortalInvoiceHistory] = None
    # Enables a customer to update their payment card details.
    payment_method_update: Optional[OwnerPortalPaymentMethodUpdate] = None
    # Enables a customer to cancel their subscription.
    subscription_cancel: Optional[OwnerPortalSubscriptionCancel] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OwnerPortalFeatures:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OwnerPortalFeatures
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OwnerPortalFeatures()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .owner_portal_customer_update import OwnerPortalCustomerUpdate
        from .owner_portal_invoice_history import OwnerPortalInvoiceHistory
        from .owner_portal_payment_method_update import OwnerPortalPaymentMethodUpdate
        from .owner_portal_subscription_cancel import OwnerPortalSubscriptionCancel

        from .owner_portal_customer_update import OwnerPortalCustomerUpdate
        from .owner_portal_invoice_history import OwnerPortalInvoiceHistory
        from .owner_portal_payment_method_update import OwnerPortalPaymentMethodUpdate
        from .owner_portal_subscription_cancel import OwnerPortalSubscriptionCancel

        fields: dict[str, Callable[[Any], None]] = {
            "customerUpdate": lambda n : setattr(self, 'customer_update', n.get_object_value(OwnerPortalCustomerUpdate)),
            "invoiceHistory": lambda n : setattr(self, 'invoice_history', n.get_object_value(OwnerPortalInvoiceHistory)),
            "paymentMethodUpdate": lambda n : setattr(self, 'payment_method_update', n.get_object_value(OwnerPortalPaymentMethodUpdate)),
            "subscriptionCancel": lambda n : setattr(self, 'subscription_cancel', n.get_object_value(OwnerPortalSubscriptionCancel)),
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
    

