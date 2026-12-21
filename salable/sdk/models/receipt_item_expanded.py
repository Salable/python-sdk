from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .receipt_line_item import ReceiptLineItem

@dataclass
class ReceiptItemExpanded(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The lineItem property
    line_item: Optional[ReceiptLineItem] = None
    # The lineItemStripeProductId property
    line_item_stripe_product_id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The quantity property
    quantity: Optional[int] = None
    # The receiptId property
    receipt_id: Optional[str] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReceiptItemExpanded:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReceiptItemExpanded
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReceiptItemExpanded()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .receipt_line_item import ReceiptLineItem

        from .receipt_line_item import ReceiptLineItem

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "lineItem": lambda n : setattr(self, 'line_item', n.get_object_value(ReceiptLineItem)),
            "lineItemStripeProductId": lambda n : setattr(self, 'line_item_stripe_product_id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "quantity": lambda n : setattr(self, 'quantity', n.get_int_value()),
            "receiptId": lambda n : setattr(self, 'receipt_id', n.get_str_value()),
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
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_object_value("lineItem", self.line_item)
        writer.write_str_value("lineItemStripeProductId", self.line_item_stripe_product_id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_int_value("quantity", self.quantity)
        writer.write_str_value("receiptId", self.receipt_id)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

