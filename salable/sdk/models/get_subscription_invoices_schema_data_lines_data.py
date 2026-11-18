from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_invoices_schema_data_lines_data_metadata import GetSubscriptionInvoicesSchema_data_lines_data_metadata
    from .get_subscription_invoices_schema_data_lines_data_parent import GetSubscriptionInvoicesSchema_data_lines_data_parent
    from .get_subscription_invoices_schema_data_lines_data_period import GetSubscriptionInvoicesSchema_data_lines_data_period
    from .get_subscription_invoices_schema_data_lines_data_plan import GetSubscriptionInvoicesSchema_data_lines_data_plan
    from .get_subscription_invoices_schema_data_lines_data_price import GetSubscriptionInvoicesSchema_data_lines_data_price
    from .get_subscription_invoices_schema_data_lines_data_pricing import GetSubscriptionInvoicesSchema_data_lines_data_pricing
    from .get_subscription_invoices_schema_data_lines_data_proration_details import GetSubscriptionInvoicesSchema_data_lines_data_proration_details

@dataclass
class GetSubscriptionInvoicesSchema_data_lines_data(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The amount property
    amount: Optional[int] = None
    # The amount_excluding_tax property
    amount_excluding_tax: Optional[int] = None
    # The currency property
    currency: Optional[str] = None
    # The description property
    description: Optional[str] = None
    # The discountable property
    discountable: Optional[bool] = None
    # The id property
    id: Optional[str] = None
    # The invoice property
    invoice: Optional[str] = None
    # The invoice_item property
    invoice_item: Optional[str] = None
    # The livemode property
    livemode: Optional[bool] = None
    # The metadata property
    metadata: Optional[GetSubscriptionInvoicesSchema_data_lines_data_metadata] = None
    # The object property
    object: Optional[str] = None
    # The parent property
    parent: Optional[GetSubscriptionInvoicesSchema_data_lines_data_parent] = None
    # The period property
    period: Optional[GetSubscriptionInvoicesSchema_data_lines_data_period] = None
    # The plan property
    plan: Optional[GetSubscriptionInvoicesSchema_data_lines_data_plan] = None
    # The price property
    price: Optional[GetSubscriptionInvoicesSchema_data_lines_data_price] = None
    # The pricing property
    pricing: Optional[GetSubscriptionInvoicesSchema_data_lines_data_pricing] = None
    # The proration property
    proration: Optional[bool] = None
    # The proration_details property
    proration_details: Optional[GetSubscriptionInvoicesSchema_data_lines_data_proration_details] = None
    # The quantity property
    quantity: Optional[int] = None
    # The subscription property
    subscription: Optional[str] = None
    # The subscription_item property
    subscription_item: Optional[str] = None
    # The type property
    type: Optional[str] = None
    # The unit_amount_excluding_tax property
    unit_amount_excluding_tax: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionInvoicesSchema_data_lines_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionInvoicesSchema_data_lines_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionInvoicesSchema_data_lines_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_invoices_schema_data_lines_data_metadata import GetSubscriptionInvoicesSchema_data_lines_data_metadata
        from .get_subscription_invoices_schema_data_lines_data_parent import GetSubscriptionInvoicesSchema_data_lines_data_parent
        from .get_subscription_invoices_schema_data_lines_data_period import GetSubscriptionInvoicesSchema_data_lines_data_period
        from .get_subscription_invoices_schema_data_lines_data_plan import GetSubscriptionInvoicesSchema_data_lines_data_plan
        from .get_subscription_invoices_schema_data_lines_data_price import GetSubscriptionInvoicesSchema_data_lines_data_price
        from .get_subscription_invoices_schema_data_lines_data_pricing import GetSubscriptionInvoicesSchema_data_lines_data_pricing
        from .get_subscription_invoices_schema_data_lines_data_proration_details import GetSubscriptionInvoicesSchema_data_lines_data_proration_details

        from .get_subscription_invoices_schema_data_lines_data_metadata import GetSubscriptionInvoicesSchema_data_lines_data_metadata
        from .get_subscription_invoices_schema_data_lines_data_parent import GetSubscriptionInvoicesSchema_data_lines_data_parent
        from .get_subscription_invoices_schema_data_lines_data_period import GetSubscriptionInvoicesSchema_data_lines_data_period
        from .get_subscription_invoices_schema_data_lines_data_plan import GetSubscriptionInvoicesSchema_data_lines_data_plan
        from .get_subscription_invoices_schema_data_lines_data_price import GetSubscriptionInvoicesSchema_data_lines_data_price
        from .get_subscription_invoices_schema_data_lines_data_pricing import GetSubscriptionInvoicesSchema_data_lines_data_pricing
        from .get_subscription_invoices_schema_data_lines_data_proration_details import GetSubscriptionInvoicesSchema_data_lines_data_proration_details

        fields: dict[str, Callable[[Any], None]] = {
            "amount": lambda n : setattr(self, 'amount', n.get_int_value()),
            "amount_excluding_tax": lambda n : setattr(self, 'amount_excluding_tax', n.get_int_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "discountable": lambda n : setattr(self, 'discountable', n.get_bool_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "invoice": lambda n : setattr(self, 'invoice', n.get_str_value()),
            "invoice_item": lambda n : setattr(self, 'invoice_item', n.get_str_value()),
            "livemode": lambda n : setattr(self, 'livemode', n.get_bool_value()),
            "metadata": lambda n : setattr(self, 'metadata', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_metadata)),
            "object": lambda n : setattr(self, 'object', n.get_str_value()),
            "parent": lambda n : setattr(self, 'parent', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_parent)),
            "period": lambda n : setattr(self, 'period', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_period)),
            "plan": lambda n : setattr(self, 'plan', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_plan)),
            "price": lambda n : setattr(self, 'price', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_price)),
            "pricing": lambda n : setattr(self, 'pricing', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_pricing)),
            "proration": lambda n : setattr(self, 'proration', n.get_bool_value()),
            "proration_details": lambda n : setattr(self, 'proration_details', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_proration_details)),
            "quantity": lambda n : setattr(self, 'quantity', n.get_int_value()),
            "subscription": lambda n : setattr(self, 'subscription', n.get_str_value()),
            "subscription_item": lambda n : setattr(self, 'subscription_item', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_str_value()),
            "unit_amount_excluding_tax": lambda n : setattr(self, 'unit_amount_excluding_tax', n.get_str_value()),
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
        writer.write_int_value("amount", self.amount)
        writer.write_int_value("amount_excluding_tax", self.amount_excluding_tax)
        writer.write_str_value("currency", self.currency)
        writer.write_str_value("description", self.description)
        writer.write_bool_value("discountable", self.discountable)
        writer.write_str_value("id", self.id)
        writer.write_str_value("invoice", self.invoice)
        writer.write_str_value("invoice_item", self.invoice_item)
        writer.write_bool_value("livemode", self.livemode)
        writer.write_object_value("metadata", self.metadata)
        writer.write_str_value("object", self.object)
        writer.write_object_value("parent", self.parent)
        writer.write_object_value("period", self.period)
        writer.write_object_value("plan", self.plan)
        writer.write_object_value("price", self.price)
        writer.write_object_value("pricing", self.pricing)
        writer.write_bool_value("proration", self.proration)
        writer.write_object_value("proration_details", self.proration_details)
        writer.write_int_value("quantity", self.quantity)
        writer.write_str_value("subscription", self.subscription)
        writer.write_str_value("subscription_item", self.subscription_item)
        writer.write_str_value("type", self.type)
        writer.write_str_value("unit_amount_excluding_tax", self.unit_amount_excluding_tax)
        writer.write_additional_data_value(self.additional_data)
    

