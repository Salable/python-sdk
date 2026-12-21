from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .receipt_batch_action_item_status import ReceiptBatchActionItem_status

@dataclass
class ReceiptBatchActionItem(Parsable):
    # The id property
    id: Optional[str] = None
    # The reason property
    reason: Optional[str] = None
    # The status property
    status: Optional[ReceiptBatchActionItem_status] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ReceiptBatchActionItem:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ReceiptBatchActionItem
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return ReceiptBatchActionItem()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .receipt_batch_action_item_status import ReceiptBatchActionItem_status

        from .receipt_batch_action_item_status import ReceiptBatchActionItem_status

        fields: dict[str, Callable[[Any], None]] = {
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "reason": lambda n : setattr(self, 'reason', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_object_value(ReceiptBatchActionItem_status)),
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
        writer.write_str_value("id", self.id)
        writer.write_str_value("reason", self.reason)
        writer.write_object_value("status", self.status)
    

