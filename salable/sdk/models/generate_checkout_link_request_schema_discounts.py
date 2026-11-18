from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class GenerateCheckoutLinkRequestSchema_discounts(Parsable):
    # The Stripe coupon ID to apply to the checkout session.
    coupon: Optional[str] = None
    # The Stripe promotion code ID to apply to the checkout session.
    promotion_code: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GenerateCheckoutLinkRequestSchema_discounts:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GenerateCheckoutLinkRequestSchema_discounts
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GenerateCheckoutLinkRequestSchema_discounts()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "coupon": lambda n : setattr(self, 'coupon', n.get_str_value()),
            "promotionCode": lambda n : setattr(self, 'promotion_code', n.get_str_value()),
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
        writer.write_str_value("coupon", self.coupon)
        writer.write_str_value("promotionCode", self.promotion_code)
    

