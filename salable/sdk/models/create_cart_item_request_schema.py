from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .create_cart_item_request_schema_interval import CreateCartItemRequestSchema_interval
    from .create_cart_item_request_schema_metadata2 import CreateCartItemRequestSchemaMetadata2

@dataclass
class CreateCartItemRequestSchema(Parsable):
    # The ID of the cart to add this item to. The cart's status must be active.
    cart_id: Optional[str] = None
    # The grantee to assign this cart item to. Pass any identifier like a user ID to assign to an individual grantee. If the value is not provided, the cart `owner` is used. To assign to a group, pass a group ID prefixed with `grp_`, useful for onboarding entire teams (only applicable to per-seat). The grantee will receive access to the plan's when the subscription is active.
    grantee: Optional[str] = None
    # The billing interval for this cart item. One of `day`, `week`, `month`, `year`. If the cart already has an interval set, this value must match it.
    interval: Optional[CreateCartItemRequestSchema_interval] = None
    # The number of intervals between billing cycles. If the cart already has an interval count set, this value must match it.
    interval_count: Optional[float] = None
    # Optional per-line-item configuration, keyed by line item slug. Use this to set the quantity for per-seat line items. Not applicable to metered line items or per-seat line items with a flat-rate billing scheme.
    metadata: Optional[CreateCartItemRequestSchemaMetadata2] = None
    # The ID of the plan to add to the cart. Each plan can only appear once per cart.
    plan_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CreateCartItemRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CreateCartItemRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CreateCartItemRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .create_cart_item_request_schema_interval import CreateCartItemRequestSchema_interval
        from .create_cart_item_request_schema_metadata2 import CreateCartItemRequestSchemaMetadata2

        from .create_cart_item_request_schema_interval import CreateCartItemRequestSchema_interval
        from .create_cart_item_request_schema_metadata2 import CreateCartItemRequestSchemaMetadata2

        fields: dict[str, Callable[[Any], None]] = {
            "cartId": lambda n : setattr(self, 'cart_id', n.get_str_value()),
            "grantee": lambda n : setattr(self, 'grantee', n.get_str_value()),
            "interval": lambda n : setattr(self, 'interval', n.get_object_value(CreateCartItemRequestSchema_interval)),
            "intervalCount": lambda n : setattr(self, 'interval_count', n.get_float_value()),
            "metadata": lambda n : setattr(self, 'metadata', n.get_object_value(CreateCartItemRequestSchemaMetadata2)),
            "planId": lambda n : setattr(self, 'plan_id', n.get_str_value()),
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
        writer.write_str_value("cartId", self.cart_id)
        writer.write_str_value("grantee", self.grantee)
        writer.write_object_value("interval", self.interval)
        writer.write_float_value("intervalCount", self.interval_count)
        writer.write_object_value("metadata", self.metadata)
        writer.write_str_value("planId", self.plan_id)
    

