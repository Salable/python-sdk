from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .discounts import Discounts
    from .generate_quick_checkout_link_request_schema_card_prefill_preference import GenerateQuickCheckoutLinkRequestSchema_cardPrefillPreference
    from .generate_quick_checkout_link_request_schema_currency import GenerateQuickCheckoutLinkRequestSchema_currency
    from .generate_quick_checkout_link_request_schema_interval import GenerateQuickCheckoutLinkRequestSchema_interval
    from .generate_quick_checkout_link_request_schema_me2 import GenerateQuickCheckoutLinkRequestSchemaMe2
    from .generate_quick_checkout_link_request_schema_payment_method_collection import GenerateQuickCheckoutLinkRequestSchema_paymentMethodCollection

@dataclass
class GenerateQuickCheckoutLinkRequestSchema(Parsable):
    # Whether to allow customers to enter promotional codes during checkout. Defaults to product setting if not specified.
    allow_promo_codes: Optional[bool] = None
    # Whether to enable automatic tax calculation based on customer location. Defaults to product setting if not specified.
    automatic_tax: Optional[bool] = None
    # The URL to redirect the customer to if they cancel the checkout. If not provided, falls back to the product default setting, then the Salable-hosted cancel page.
    cancel_url: Optional[str] = None
    # Controls how saved payment methods are handled. Options: "always" (always save), "choice" (customer chooses), "none" (never save). Defaults to product setting if not specified.
    card_prefill_preference: Optional[GenerateQuickCheckoutLinkRequestSchema_cardPrefillPreference] = None
    # Whether to collect the customer billing address during checkout. Defaults to product setting if not specified.
    collect_billing_address: Optional[bool] = None
    # Whether to collect the customer shipping address during checkout. Defaults to product setting if not specified.
    collect_shipping_address: Optional[bool] = None
    # The case-insensitive three-letter ISO 4217 currency code (e.g., USD, GBP, EUR). Input is normalized to canonical uppercase. If not provided the checkout will use geolocation. For geolocation to work all line item prices on the plan must have the same default currency.
    currency: Optional[GenerateQuickCheckoutLinkRequestSchema_currency] = None
    # A single Stripe coupon or promotion code to apply to the checkout session.
    discounts: Optional[list[Discounts]] = None
    # The email address of the customer. If the owner already exists in the system and does not have a Stripe email it will be used to either create or update the Stripe customer record.
    email: Optional[str] = None
    # The unique identifier for the grantee who will receive access. Can be an individual grantee ID or a group ID (starting with grp_). If not provided, a new group will be created for the owner.
    grantee: Optional[str] = None
    # The billing interval for recurring charges (e.g., month, year). Required for subscription mode. Set to null for one-time payments.
    interval: Optional[GenerateQuickCheckoutLinkRequestSchema_interval] = None
    # The number of intervals between billings. For example, intervalCount of 3 with interval of month represents billing every 3 months.
    interval_count: Optional[float] = None
    # Optionally set config for each line item by using the line item slug as the key in the object.
    metadata: Optional[GenerateQuickCheckoutLinkRequestSchemaMe2] = None
    # The unique identifier for the owner who will purchase the subscription
    owner: Optional[str] = None
    # Whether a card is required at checkout. Applies only when trial days are set on the plan or in the checkout. `always` sets the card to be required, `if_required` sets the checkout to be cardless but cannot be used if any one-off line items are included on the plan. Defaults to the plan's product settings trial card behaviour.
    payment_method_collection: Optional[GenerateQuickCheckoutLinkRequestSchema_paymentMethodCollection] = None
    # The unique identifier of the plan to checkout
    plan_id: Optional[str] = None
    # The URL to redirect the customer to after successful payment. If not provided, falls back to the product default setting, then the Salable-hosted success page.
    success_url: Optional[str] = None
    # The number of days for the trial period on subscription. If not provided, falls back to the plan default trial period.
    trial_period_days: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GenerateQuickCheckoutLinkRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GenerateQuickCheckoutLinkRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GenerateQuickCheckoutLinkRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .discounts import Discounts
        from .generate_quick_checkout_link_request_schema_card_prefill_preference import GenerateQuickCheckoutLinkRequestSchema_cardPrefillPreference
        from .generate_quick_checkout_link_request_schema_currency import GenerateQuickCheckoutLinkRequestSchema_currency
        from .generate_quick_checkout_link_request_schema_interval import GenerateQuickCheckoutLinkRequestSchema_interval
        from .generate_quick_checkout_link_request_schema_me2 import GenerateQuickCheckoutLinkRequestSchemaMe2
        from .generate_quick_checkout_link_request_schema_payment_method_collection import GenerateQuickCheckoutLinkRequestSchema_paymentMethodCollection

        from .discounts import Discounts
        from .generate_quick_checkout_link_request_schema_card_prefill_preference import GenerateQuickCheckoutLinkRequestSchema_cardPrefillPreference
        from .generate_quick_checkout_link_request_schema_currency import GenerateQuickCheckoutLinkRequestSchema_currency
        from .generate_quick_checkout_link_request_schema_interval import GenerateQuickCheckoutLinkRequestSchema_interval
        from .generate_quick_checkout_link_request_schema_me2 import GenerateQuickCheckoutLinkRequestSchemaMe2
        from .generate_quick_checkout_link_request_schema_payment_method_collection import GenerateQuickCheckoutLinkRequestSchema_paymentMethodCollection

        fields: dict[str, Callable[[Any], None]] = {
            "allowPromoCodes": lambda n : setattr(self, 'allow_promo_codes', n.get_bool_value()),
            "automaticTax": lambda n : setattr(self, 'automatic_tax', n.get_bool_value()),
            "cancelUrl": lambda n : setattr(self, 'cancel_url', n.get_str_value()),
            "cardPrefillPreference": lambda n : setattr(self, 'card_prefill_preference', n.get_enum_value(GenerateQuickCheckoutLinkRequestSchema_cardPrefillPreference)),
            "collectBillingAddress": lambda n : setattr(self, 'collect_billing_address', n.get_bool_value()),
            "collectShippingAddress": lambda n : setattr(self, 'collect_shipping_address', n.get_bool_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_enum_value(GenerateQuickCheckoutLinkRequestSchema_currency)),
            "discounts": lambda n : setattr(self, 'discounts', n.get_collection_of_object_values(Discounts)),
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
            "grantee": lambda n : setattr(self, 'grantee', n.get_str_value()),
            "interval": lambda n : setattr(self, 'interval', n.get_object_value(GenerateQuickCheckoutLinkRequestSchema_interval)),
            "intervalCount": lambda n : setattr(self, 'interval_count', n.get_float_value()),
            "metadata": lambda n : setattr(self, 'metadata', n.get_object_value(GenerateQuickCheckoutLinkRequestSchemaMe2)),
            "owner": lambda n : setattr(self, 'owner', n.get_str_value()),
            "paymentMethodCollection": lambda n : setattr(self, 'payment_method_collection', n.get_enum_value(GenerateQuickCheckoutLinkRequestSchema_paymentMethodCollection)),
            "planId": lambda n : setattr(self, 'plan_id', n.get_str_value()),
            "successUrl": lambda n : setattr(self, 'success_url', n.get_str_value()),
            "trialPeriodDays": lambda n : setattr(self, 'trial_period_days', n.get_float_value()),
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
        writer.write_bool_value("allowPromoCodes", self.allow_promo_codes)
        writer.write_bool_value("automaticTax", self.automatic_tax)
        writer.write_str_value("cancelUrl", self.cancel_url)
        writer.write_enum_value("cardPrefillPreference", self.card_prefill_preference)
        writer.write_bool_value("collectBillingAddress", self.collect_billing_address)
        writer.write_bool_value("collectShippingAddress", self.collect_shipping_address)
        writer.write_enum_value("currency", self.currency)
        writer.write_collection_of_object_values("discounts", self.discounts)
        writer.write_str_value("email", self.email)
        writer.write_str_value("grantee", self.grantee)
        writer.write_object_value("interval", self.interval)
        writer.write_float_value("intervalCount", self.interval_count)
        writer.write_object_value("metadata", self.metadata)
        writer.write_str_value("owner", self.owner)
        writer.write_enum_value("paymentMethodCollection", self.payment_method_collection)
        writer.write_str_value("planId", self.plan_id)
        writer.write_str_value("successUrl", self.success_url)
        writer.write_float_value("trialPeriodDays", self.trial_period_days)
    

