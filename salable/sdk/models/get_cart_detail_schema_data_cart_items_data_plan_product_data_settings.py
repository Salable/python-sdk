from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_cancel_url import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_cancelUrl
    from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_success_url import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrl
    from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_trial_card_behaviour import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_trialCardBehaviour

@dataclass
class GetCartDetailSchema_data_cartItems_data_plan_product_data_settings(Parsable):
    # The allowPromoCodes property
    allow_promo_codes: Optional[bool] = None
    # The automaticTax property
    automatic_tax: Optional[bool] = None
    # The cancelUrl property
    cancel_url: Optional[GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_cancelUrl] = None
    # The collectBillingAddress property
    collect_billing_address: Optional[bool] = None
    # The collectShippingAddress property
    collect_shipping_address: Optional[bool] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The pastDueEntitlements property
    past_due_entitlements: Optional[bool] = None
    # The productId property
    product_id: Optional[str] = None
    # The successUrl property
    success_url: Optional[GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrl] = None
    # The trialCardBehaviour property
    trial_card_behaviour: Optional[GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_trialCardBehaviour] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetCartDetailSchema_data_cartItems_data_plan_product_data_settings:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetCartDetailSchema_data_cartItems_data_plan_product_data_settings
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetCartDetailSchema_data_cartItems_data_plan_product_data_settings()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_cancel_url import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_cancelUrl
        from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_success_url import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrl
        from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_trial_card_behaviour import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_trialCardBehaviour

        from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_cancel_url import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_cancelUrl
        from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_success_url import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrl
        from .get_cart_detail_schema_data_cart_items_data_plan_product_data_settings_trial_card_behaviour import GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_trialCardBehaviour

        fields: dict[str, Callable[[Any], None]] = {
            "allowPromoCodes": lambda n : setattr(self, 'allow_promo_codes', n.get_bool_value()),
            "automaticTax": lambda n : setattr(self, 'automatic_tax', n.get_bool_value()),
            "cancelUrl": lambda n : setattr(self, 'cancel_url', n.get_object_value(GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_cancelUrl)),
            "collectBillingAddress": lambda n : setattr(self, 'collect_billing_address', n.get_bool_value()),
            "collectShippingAddress": lambda n : setattr(self, 'collect_shipping_address', n.get_bool_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "pastDueEntitlements": lambda n : setattr(self, 'past_due_entitlements', n.get_bool_value()),
            "productId": lambda n : setattr(self, 'product_id', n.get_str_value()),
            "successUrl": lambda n : setattr(self, 'success_url', n.get_object_value(GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_successUrl)),
            "trialCardBehaviour": lambda n : setattr(self, 'trial_card_behaviour', n.get_object_value(GetCartDetailSchema_data_cartItems_data_plan_product_data_settings_trialCardBehaviour)),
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
        writer.write_bool_value("allowPromoCodes", self.allow_promo_codes)
        writer.write_bool_value("automaticTax", self.automatic_tax)
        writer.write_object_value("cancelUrl", self.cancel_url)
        writer.write_bool_value("collectBillingAddress", self.collect_billing_address)
        writer.write_bool_value("collectShippingAddress", self.collect_shipping_address)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_bool_value("pastDueEntitlements", self.past_due_entitlements)
        writer.write_str_value("productId", self.product_id)
        writer.write_object_value("successUrl", self.success_url)
        writer.write_object_value("trialCardBehaviour", self.trial_card_behaviour)
        writer.write_str_value("updatedAt", self.updated_at)
    

