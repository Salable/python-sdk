from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .create_cart_request_schema_currency import CreateCartRequestSchema_currency
    from .create_cart_request_schema_interval import CreateCartRequestSchema_interval

@dataclass
class CreateCartRequestSchema(Parsable):
    # The case-insensitive three-letter ISO 4217 currency code for the cart. Input is normalized to canonical uppercase. If currency is not provided and all line items have the same default currency, the cart will use Geolocation.
    currency: Optional[CreateCartRequestSchema_currency] = None
    # The billing interval for the cart. If set to one of `day`, `week`, `month`, `year`. Must be set alongside `intervalCount`. If set to `null` the cart will be treated as a one off purchase.
    interval: Optional[CreateCartRequestSchema_interval] = None
    # The number of intervals between billing cycles. Must be set if `interval` is not `null`.
    interval_count: Optional[float] = None
    # An owner is the tenant a subscription, cart, receipt, or usage record belongs to. Usually a team, organization, or workspace ID, or the user ID for single-user products.
    owner: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateCartRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateCartRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateCartRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .create_cart_request_schema_currency import CreateCartRequestSchema_currency
        from .create_cart_request_schema_interval import CreateCartRequestSchema_interval

        from .create_cart_request_schema_currency import CreateCartRequestSchema_currency
        from .create_cart_request_schema_interval import CreateCartRequestSchema_interval

        fields: dict[str, Callable[[Any], None]] = {
            "currency": lambda n : setattr(self, 'currency', n.get_enum_value(CreateCartRequestSchema_currency)),
            "interval": lambda n : setattr(self, 'interval', n.get_object_value(CreateCartRequestSchema_interval)),
            "intervalCount": lambda n : setattr(self, 'interval_count', n.get_float_value()),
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
        writer.write_enum_value("currency", self.currency)
        writer.write_object_value("interval", self.interval)
        writer.write_float_value("intervalCount", self.interval_count)
        writer.write_str_value("owner", self.owner)
    

