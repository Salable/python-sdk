from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_invoices_schema_data_automatic_tax import GetSubscriptionInvoicesSchema_data_automatic_tax
    from .get_subscription_invoices_schema_data_customer_address import GetSubscriptionInvoicesSchema_data_customer_address
    from .get_subscription_invoices_schema_data_issuer import GetSubscriptionInvoicesSchema_data_issuer
    from .get_subscription_invoices_schema_data_lines import GetSubscriptionInvoicesSchema_data_lines
    from .get_subscription_invoices_schema_data_metadata import GetSubscriptionInvoicesSchema_data_metadata
    from .get_subscription_invoices_schema_data_parent import GetSubscriptionInvoicesSchema_data_parent
    from .get_subscription_invoices_schema_data_payment_settings import GetSubscriptionInvoicesSchema_data_payment_settings
    from .get_subscription_invoices_schema_data_status import GetSubscriptionInvoicesSchema_data_status
    from .get_subscription_invoices_schema_data_status_transitions import GetSubscriptionInvoicesSchema_data_status_transitions
    from .get_subscription_invoices_schema_data_subscription_details import GetSubscriptionInvoicesSchema_data_subscription_details

@dataclass
class GetSubscriptionInvoicesSchema_data(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The account_country property
    account_country: Optional[str] = None
    # The account_name property
    account_name: Optional[str] = None
    # The amount_due property
    amount_due: Optional[int] = None
    # The amount_overpaid property
    amount_overpaid: Optional[int] = None
    # The amount_paid property
    amount_paid: Optional[int] = None
    # The amount_remaining property
    amount_remaining: Optional[int] = None
    # The amount_shipping property
    amount_shipping: Optional[int] = None
    # The application property
    application: Optional[str] = None
    # The attempt_count property
    attempt_count: Optional[int] = None
    # The attempted property
    attempted: Optional[bool] = None
    # The auto_advance property
    auto_advance: Optional[bool] = None
    # The automatic_tax property
    automatic_tax: Optional[GetSubscriptionInvoicesSchema_data_automatic_tax] = None
    # The billing_reason property
    billing_reason: Optional[str] = None
    # The collection_method property
    collection_method: Optional[str] = None
    # The created property
    created: Optional[int] = None
    # The currency property
    currency: Optional[str] = None
    # The customer property
    customer: Optional[str] = None
    # The customer_address property
    customer_address: Optional[GetSubscriptionInvoicesSchema_data_customer_address] = None
    # The customer_email property
    customer_email: Optional[str] = None
    # The customer_name property
    customer_name: Optional[str] = None
    # The customer_tax_exempt property
    customer_tax_exempt: Optional[str] = None
    # The effective_at property
    effective_at: Optional[int] = None
    # The ending_balance property
    ending_balance: Optional[int] = None
    # The hosted_invoice_url property
    hosted_invoice_url: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The invoice_pdf property
    invoice_pdf: Optional[str] = None
    # The issuer property
    issuer: Optional[GetSubscriptionInvoicesSchema_data_issuer] = None
    # The lines property
    lines: Optional[GetSubscriptionInvoicesSchema_data_lines] = None
    # The livemode property
    livemode: Optional[bool] = None
    # The metadata property
    metadata: Optional[GetSubscriptionInvoicesSchema_data_metadata] = None
    # The number property
    number: Optional[str] = None
    # The object property
    object: Optional[str] = None
    # The paid property
    paid: Optional[bool] = None
    # The paid_out_of_band property
    paid_out_of_band: Optional[bool] = None
    # The parent property
    parent: Optional[GetSubscriptionInvoicesSchema_data_parent] = None
    # The payment_settings property
    payment_settings: Optional[GetSubscriptionInvoicesSchema_data_payment_settings] = None
    # The period_end property
    period_end: Optional[int] = None
    # The period_start property
    period_start: Optional[int] = None
    # The post_payment_credit_notes_amount property
    post_payment_credit_notes_amount: Optional[int] = None
    # The pre_payment_credit_notes_amount property
    pre_payment_credit_notes_amount: Optional[int] = None
    # The starting_balance property
    starting_balance: Optional[int] = None
    # The status property
    status: Optional[GetSubscriptionInvoicesSchema_data_status] = None
    # The status_transitions property
    status_transitions: Optional[GetSubscriptionInvoicesSchema_data_status_transitions] = None
    # The subscription property
    subscription: Optional[str] = None
    # The subscription_details property
    subscription_details: Optional[GetSubscriptionInvoicesSchema_data_subscription_details] = None
    # The subtotal property
    subtotal: Optional[int] = None
    # The subtotal_excluding_tax property
    subtotal_excluding_tax: Optional[int] = None
    # The total property
    total: Optional[int] = None
    # The total_excluding_tax property
    total_excluding_tax: Optional[int] = None
    # The webhooks_delivered_at property
    webhooks_delivered_at: Optional[int] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionInvoicesSchema_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionInvoicesSchema_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionInvoicesSchema_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_invoices_schema_data_automatic_tax import GetSubscriptionInvoicesSchema_data_automatic_tax
        from .get_subscription_invoices_schema_data_customer_address import GetSubscriptionInvoicesSchema_data_customer_address
        from .get_subscription_invoices_schema_data_issuer import GetSubscriptionInvoicesSchema_data_issuer
        from .get_subscription_invoices_schema_data_lines import GetSubscriptionInvoicesSchema_data_lines
        from .get_subscription_invoices_schema_data_metadata import GetSubscriptionInvoicesSchema_data_metadata
        from .get_subscription_invoices_schema_data_parent import GetSubscriptionInvoicesSchema_data_parent
        from .get_subscription_invoices_schema_data_payment_settings import GetSubscriptionInvoicesSchema_data_payment_settings
        from .get_subscription_invoices_schema_data_status import GetSubscriptionInvoicesSchema_data_status
        from .get_subscription_invoices_schema_data_status_transitions import GetSubscriptionInvoicesSchema_data_status_transitions
        from .get_subscription_invoices_schema_data_subscription_details import GetSubscriptionInvoicesSchema_data_subscription_details

        from .get_subscription_invoices_schema_data_automatic_tax import GetSubscriptionInvoicesSchema_data_automatic_tax
        from .get_subscription_invoices_schema_data_customer_address import GetSubscriptionInvoicesSchema_data_customer_address
        from .get_subscription_invoices_schema_data_issuer import GetSubscriptionInvoicesSchema_data_issuer
        from .get_subscription_invoices_schema_data_lines import GetSubscriptionInvoicesSchema_data_lines
        from .get_subscription_invoices_schema_data_metadata import GetSubscriptionInvoicesSchema_data_metadata
        from .get_subscription_invoices_schema_data_parent import GetSubscriptionInvoicesSchema_data_parent
        from .get_subscription_invoices_schema_data_payment_settings import GetSubscriptionInvoicesSchema_data_payment_settings
        from .get_subscription_invoices_schema_data_status import GetSubscriptionInvoicesSchema_data_status
        from .get_subscription_invoices_schema_data_status_transitions import GetSubscriptionInvoicesSchema_data_status_transitions
        from .get_subscription_invoices_schema_data_subscription_details import GetSubscriptionInvoicesSchema_data_subscription_details

        fields: dict[str, Callable[[Any], None]] = {
            "account_country": lambda n : setattr(self, 'account_country', n.get_str_value()),
            "account_name": lambda n : setattr(self, 'account_name', n.get_str_value()),
            "amount_due": lambda n : setattr(self, 'amount_due', n.get_int_value()),
            "amount_overpaid": lambda n : setattr(self, 'amount_overpaid', n.get_int_value()),
            "amount_paid": lambda n : setattr(self, 'amount_paid', n.get_int_value()),
            "amount_remaining": lambda n : setattr(self, 'amount_remaining', n.get_int_value()),
            "amount_shipping": lambda n : setattr(self, 'amount_shipping', n.get_int_value()),
            "application": lambda n : setattr(self, 'application', n.get_str_value()),
            "attempt_count": lambda n : setattr(self, 'attempt_count', n.get_int_value()),
            "attempted": lambda n : setattr(self, 'attempted', n.get_bool_value()),
            "auto_advance": lambda n : setattr(self, 'auto_advance', n.get_bool_value()),
            "automatic_tax": lambda n : setattr(self, 'automatic_tax', n.get_object_value(GetSubscriptionInvoicesSchema_data_automatic_tax)),
            "billing_reason": lambda n : setattr(self, 'billing_reason', n.get_str_value()),
            "collection_method": lambda n : setattr(self, 'collection_method', n.get_str_value()),
            "created": lambda n : setattr(self, 'created', n.get_int_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_str_value()),
            "customer": lambda n : setattr(self, 'customer', n.get_str_value()),
            "customer_address": lambda n : setattr(self, 'customer_address', n.get_object_value(GetSubscriptionInvoicesSchema_data_customer_address)),
            "customer_email": lambda n : setattr(self, 'customer_email', n.get_str_value()),
            "customer_name": lambda n : setattr(self, 'customer_name', n.get_str_value()),
            "customer_tax_exempt": lambda n : setattr(self, 'customer_tax_exempt', n.get_str_value()),
            "effective_at": lambda n : setattr(self, 'effective_at', n.get_int_value()),
            "ending_balance": lambda n : setattr(self, 'ending_balance', n.get_int_value()),
            "hosted_invoice_url": lambda n : setattr(self, 'hosted_invoice_url', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "invoice_pdf": lambda n : setattr(self, 'invoice_pdf', n.get_str_value()),
            "issuer": lambda n : setattr(self, 'issuer', n.get_object_value(GetSubscriptionInvoicesSchema_data_issuer)),
            "lines": lambda n : setattr(self, 'lines', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines)),
            "livemode": lambda n : setattr(self, 'livemode', n.get_bool_value()),
            "metadata": lambda n : setattr(self, 'metadata', n.get_object_value(GetSubscriptionInvoicesSchema_data_metadata)),
            "number": lambda n : setattr(self, 'number', n.get_str_value()),
            "object": lambda n : setattr(self, 'object', n.get_str_value()),
            "paid": lambda n : setattr(self, 'paid', n.get_bool_value()),
            "paid_out_of_band": lambda n : setattr(self, 'paid_out_of_band', n.get_bool_value()),
            "parent": lambda n : setattr(self, 'parent', n.get_object_value(GetSubscriptionInvoicesSchema_data_parent)),
            "payment_settings": lambda n : setattr(self, 'payment_settings', n.get_object_value(GetSubscriptionInvoicesSchema_data_payment_settings)),
            "period_end": lambda n : setattr(self, 'period_end', n.get_int_value()),
            "period_start": lambda n : setattr(self, 'period_start', n.get_int_value()),
            "post_payment_credit_notes_amount": lambda n : setattr(self, 'post_payment_credit_notes_amount', n.get_int_value()),
            "pre_payment_credit_notes_amount": lambda n : setattr(self, 'pre_payment_credit_notes_amount', n.get_int_value()),
            "starting_balance": lambda n : setattr(self, 'starting_balance', n.get_int_value()),
            "status": lambda n : setattr(self, 'status', n.get_object_value(GetSubscriptionInvoicesSchema_data_status)),
            "status_transitions": lambda n : setattr(self, 'status_transitions', n.get_object_value(GetSubscriptionInvoicesSchema_data_status_transitions)),
            "subscription": lambda n : setattr(self, 'subscription', n.get_str_value()),
            "subscription_details": lambda n : setattr(self, 'subscription_details', n.get_object_value(GetSubscriptionInvoicesSchema_data_subscription_details)),
            "subtotal": lambda n : setattr(self, 'subtotal', n.get_int_value()),
            "subtotal_excluding_tax": lambda n : setattr(self, 'subtotal_excluding_tax', n.get_int_value()),
            "total": lambda n : setattr(self, 'total', n.get_int_value()),
            "total_excluding_tax": lambda n : setattr(self, 'total_excluding_tax', n.get_int_value()),
            "webhooks_delivered_at": lambda n : setattr(self, 'webhooks_delivered_at', n.get_int_value()),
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
        writer.write_str_value("account_country", self.account_country)
        writer.write_str_value("account_name", self.account_name)
        writer.write_int_value("amount_due", self.amount_due)
        writer.write_int_value("amount_overpaid", self.amount_overpaid)
        writer.write_int_value("amount_paid", self.amount_paid)
        writer.write_int_value("amount_remaining", self.amount_remaining)
        writer.write_int_value("amount_shipping", self.amount_shipping)
        writer.write_str_value("application", self.application)
        writer.write_int_value("attempt_count", self.attempt_count)
        writer.write_bool_value("attempted", self.attempted)
        writer.write_bool_value("auto_advance", self.auto_advance)
        writer.write_object_value("automatic_tax", self.automatic_tax)
        writer.write_str_value("billing_reason", self.billing_reason)
        writer.write_str_value("collection_method", self.collection_method)
        writer.write_int_value("created", self.created)
        writer.write_str_value("currency", self.currency)
        writer.write_str_value("customer", self.customer)
        writer.write_object_value("customer_address", self.customer_address)
        writer.write_str_value("customer_email", self.customer_email)
        writer.write_str_value("customer_name", self.customer_name)
        writer.write_str_value("customer_tax_exempt", self.customer_tax_exempt)
        writer.write_int_value("effective_at", self.effective_at)
        writer.write_int_value("ending_balance", self.ending_balance)
        writer.write_str_value("hosted_invoice_url", self.hosted_invoice_url)
        writer.write_str_value("id", self.id)
        writer.write_str_value("invoice_pdf", self.invoice_pdf)
        writer.write_object_value("issuer", self.issuer)
        writer.write_object_value("lines", self.lines)
        writer.write_bool_value("livemode", self.livemode)
        writer.write_object_value("metadata", self.metadata)
        writer.write_str_value("number", self.number)
        writer.write_str_value("object", self.object)
        writer.write_bool_value("paid", self.paid)
        writer.write_bool_value("paid_out_of_band", self.paid_out_of_band)
        writer.write_object_value("parent", self.parent)
        writer.write_object_value("payment_settings", self.payment_settings)
        writer.write_int_value("period_end", self.period_end)
        writer.write_int_value("period_start", self.period_start)
        writer.write_int_value("post_payment_credit_notes_amount", self.post_payment_credit_notes_amount)
        writer.write_int_value("pre_payment_credit_notes_amount", self.pre_payment_credit_notes_amount)
        writer.write_int_value("starting_balance", self.starting_balance)
        writer.write_object_value("status", self.status)
        writer.write_object_value("status_transitions", self.status_transitions)
        writer.write_str_value("subscription", self.subscription)
        writer.write_object_value("subscription_details", self.subscription_details)
        writer.write_int_value("subtotal", self.subtotal)
        writer.write_int_value("subtotal_excluding_tax", self.subtotal_excluding_tax)
        writer.write_int_value("total", self.total)
        writer.write_int_value("total_excluding_tax", self.total_excluding_tax)
        writer.write_int_value("webhooks_delivered_at", self.webhooks_delivered_at)
        writer.write_additional_data_value(self.additional_data)
    

