from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .batch_receipt_actions_request_schema_action import BatchReceiptActionsRequestSchema_action

@dataclass
class BatchReceiptActionsRequestSchema(Parsable):
    # The action property
    action: Optional[BatchReceiptActionsRequestSchema_action] = None
    # The receiptIds property
    receipt_ids: Optional[list[str]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BatchReceiptActionsRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BatchReceiptActionsRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BatchReceiptActionsRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .batch_receipt_actions_request_schema_action import BatchReceiptActionsRequestSchema_action

        from .batch_receipt_actions_request_schema_action import BatchReceiptActionsRequestSchema_action

        fields: dict[str, Callable[[Any], None]] = {
            "action": lambda n : setattr(self, 'action', n.get_enum_value(BatchReceiptActionsRequestSchema_action)),
            "receiptIds": lambda n : setattr(self, 'receipt_ids', n.get_collection_of_primitive_values(str)),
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
        writer.write_enum_value("action", self.action)
        writer.write_collection_of_primitive_values("receiptIds", self.receipt_ids)
    

