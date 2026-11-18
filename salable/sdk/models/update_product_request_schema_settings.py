from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_product_request_schema_settings_card_prefill_preference import UpdateProductRequestSchema_settings_cardPrefillPreference
    from .update_product_request_schema_settings_trial_card_behaviour import UpdateProductRequestSchema_settings_trialCardBehaviour

@dataclass
class UpdateProductRequestSchema_settings(Parsable):
    """
    Product settings to update.
    """
    # Whether to allow customers to enter promotional codes during checkout.
    allow_promo_codes: Optional[bool] = None
    # Whether to enable automatic tax calculation based on customer location.
    automatic_tax: Optional[bool] = None
    # URL to redirect customers to if they abandon checkout.
    cancel_url: Optional[str] = None
    # Controls whether to prefill the customer's saved card details at checkout. One of `none`, `always`, `choice`.
    card_prefill_preference: Optional[UpdateProductRequestSchema_settings_cardPrefillPreference] = None
    # Whether to collect the customer's billing address during checkout.
    collect_billing_address: Optional[bool] = None
    # Whether to collect the customer's shipping address during checkout.
    collect_shipping_address: Optional[bool] = None
    # Whether customers with past due subscriptions retain their entitlements.
    past_due_entitlements: Optional[bool] = None
    # URL to redirect customers to after a successful checkout.
    success_url: Optional[str] = None
    # The default for whether a card is required at checkout for plans under this product. Applies only when trial days are set on the plan or in the checkout. `always` sets the card to be required, `if_required` sets the checkout to be cardless.
    trial_card_behaviour: Optional[UpdateProductRequestSchema_settings_trialCardBehaviour] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateProductRequestSchema_settings:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateProductRequestSchema_settings
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateProductRequestSchema_settings()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_product_request_schema_settings_card_prefill_preference import UpdateProductRequestSchema_settings_cardPrefillPreference
        from .update_product_request_schema_settings_trial_card_behaviour import UpdateProductRequestSchema_settings_trialCardBehaviour

        from .update_product_request_schema_settings_card_prefill_preference import UpdateProductRequestSchema_settings_cardPrefillPreference
        from .update_product_request_schema_settings_trial_card_behaviour import UpdateProductRequestSchema_settings_trialCardBehaviour

        fields: dict[str, Callable[[Any], None]] = {
            "allowPromoCodes": lambda n : setattr(self, 'allow_promo_codes', n.get_bool_value()),
            "automaticTax": lambda n : setattr(self, 'automatic_tax', n.get_bool_value()),
            "cancelUrl": lambda n : setattr(self, 'cancel_url', n.get_str_value()),
            "cardPrefillPreference": lambda n : setattr(self, 'card_prefill_preference', n.get_enum_value(UpdateProductRequestSchema_settings_cardPrefillPreference)),
            "collectBillingAddress": lambda n : setattr(self, 'collect_billing_address', n.get_bool_value()),
            "collectShippingAddress": lambda n : setattr(self, 'collect_shipping_address', n.get_bool_value()),
            "pastDueEntitlements": lambda n : setattr(self, 'past_due_entitlements', n.get_bool_value()),
            "successUrl": lambda n : setattr(self, 'success_url', n.get_str_value()),
            "trialCardBehaviour": lambda n : setattr(self, 'trial_card_behaviour', n.get_enum_value(UpdateProductRequestSchema_settings_trialCardBehaviour)),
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
        writer.write_bool_value("pastDueEntitlements", self.past_due_entitlements)
        writer.write_str_value("successUrl", self.success_url)
        writer.write_enum_value("trialCardBehaviour", self.trial_card_behaviour)
    

