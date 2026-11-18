from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .generate_checkout_link_request_schema_card_prefill_preference import GenerateCheckoutLinkRequestSchema_cardPrefillPreference
    from .generate_checkout_link_request_schema_discounts import GenerateCheckoutLinkRequestSchema_discounts
    from .generate_checkout_link_request_schema_payment_method_collection import GenerateCheckoutLinkRequestSchema_paymentMethodCollection

@dataclass
class GenerateCheckoutLinkRequestSchema(Parsable):
    # The allowPromoCodes property
    allow_promo_codes: Optional[bool] = None
    # The automaticTax property
    automatic_tax: Optional[bool] = None
    # The cancelUrl property
    cancel_url: Optional[str] = None
    # The cardPrefillPreference property
    card_prefill_preference: Optional[GenerateCheckoutLinkRequestSchema_cardPrefillPreference] = None
    # The collectBillingAddress property
    collect_billing_address: Optional[bool] = None
    # The collectShippingAddress property
    collect_shipping_address: Optional[bool] = None
    # A single Stripe coupon or promotion code to apply to the checkout session.
    discounts: Optional[list[GenerateCheckoutLinkRequestSchema_discounts]] = None
    # The email property
    email: Optional[str] = None
    # Whether a card is required at checkout. Applies only when trial days are set on a plan or in the checkout. `always` sets the card to be required, `if_required` sets the checkout to be cardless but cannot be used if any one-off line items are included on any of the plans. This is only required when the plans' parent product settings have differing trial card behaviour.
    payment_method_collection: Optional[GenerateCheckoutLinkRequestSchema_paymentMethodCollection] = None
    # The successUrl property
    success_url: Optional[str] = None
    # The trialPeriodDays property
    trial_period_days: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GenerateCheckoutLinkRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GenerateCheckoutLinkRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GenerateCheckoutLinkRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .generate_checkout_link_request_schema_card_prefill_preference import GenerateCheckoutLinkRequestSchema_cardPrefillPreference
        from .generate_checkout_link_request_schema_discounts import GenerateCheckoutLinkRequestSchema_discounts
        from .generate_checkout_link_request_schema_payment_method_collection import GenerateCheckoutLinkRequestSchema_paymentMethodCollection

        from .generate_checkout_link_request_schema_card_prefill_preference import GenerateCheckoutLinkRequestSchema_cardPrefillPreference
        from .generate_checkout_link_request_schema_discounts import GenerateCheckoutLinkRequestSchema_discounts
        from .generate_checkout_link_request_schema_payment_method_collection import GenerateCheckoutLinkRequestSchema_paymentMethodCollection

        fields: dict[str, Callable[[Any], None]] = {
            "allowPromoCodes": lambda n : setattr(self, 'allow_promo_codes', n.get_bool_value()),
            "automaticTax": lambda n : setattr(self, 'automatic_tax', n.get_bool_value()),
            "cancelUrl": lambda n : setattr(self, 'cancel_url', n.get_str_value()),
            "cardPrefillPreference": lambda n : setattr(self, 'card_prefill_preference', n.get_enum_value(GenerateCheckoutLinkRequestSchema_cardPrefillPreference)),
            "collectBillingAddress": lambda n : setattr(self, 'collect_billing_address', n.get_bool_value()),
            "collectShippingAddress": lambda n : setattr(self, 'collect_shipping_address', n.get_bool_value()),
            "discounts": lambda n : setattr(self, 'discounts', n.get_collection_of_object_values(GenerateCheckoutLinkRequestSchema_discounts)),
            "email": lambda n : setattr(self, 'email', n.get_str_value()),
            "paymentMethodCollection": lambda n : setattr(self, 'payment_method_collection', n.get_enum_value(GenerateCheckoutLinkRequestSchema_paymentMethodCollection)),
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
        writer.write_collection_of_object_values("discounts", self.discounts)
        writer.write_str_value("email", self.email)
        writer.write_enum_value("paymentMethodCollection", self.payment_method_collection)
        writer.write_str_value("successUrl", self.success_url)
        writer.write_float_value("trialPeriodDays", self.trial_period_days)
    

