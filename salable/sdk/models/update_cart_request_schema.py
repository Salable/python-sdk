from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_cart_request_schema_cart_items import UpdateCartRequestSchema_cartItems
    from .update_cart_request_schema_currency import UpdateCartRequestSchema_currency

@dataclass
class UpdateCartRequestSchema(Parsable):
    # The cartItems property
    cart_items: Optional[list[UpdateCartRequestSchema_cartItems]] = None
    # The case-insensitive three-letter ISO 4217 currency code for the cart. Input is normalized to canonical uppercase. Omit this property to leave the currency unchanged, or set it to `null` to clear the cart currency.
    currency: Optional[UpdateCartRequestSchema_currency] = None
    # An owner is the tenant a subscription, cart, receipt, or usage record belongs to. Usually a team, organization, or workspace ID, or the user ID for single-user products.
    owner: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateCartRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateCartRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateCartRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_cart_request_schema_cart_items import UpdateCartRequestSchema_cartItems
        from .update_cart_request_schema_currency import UpdateCartRequestSchema_currency

        from .update_cart_request_schema_cart_items import UpdateCartRequestSchema_cartItems
        from .update_cart_request_schema_currency import UpdateCartRequestSchema_currency

        fields: dict[str, Callable[[Any], None]] = {
            "cartItems": lambda n : setattr(self, 'cart_items', n.get_collection_of_object_values(UpdateCartRequestSchema_cartItems)),
            "currency": lambda n : setattr(self, 'currency', n.get_object_value(UpdateCartRequestSchema_currency)),
            "owner": lambda n : setattr(self, 'owner', n.get_str_value()),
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
        writer.write_collection_of_object_values("cartItems", self.cart_items)
        writer.write_object_value("currency", self.currency)
        writer.write_str_value("owner", self.owner)
    

