from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .subscription_batch_action_item import SubscriptionBatchActionItem

@dataclass
class SubscriptionBatchActionResult(Parsable):
    # The failed property
    failed: Optional[float] = None
    # The results property
    results: Optional[list[SubscriptionBatchActionItem]] = None
    # The skipped property
    skipped: Optional[float] = None
    # The succeeded property
    succeeded: Optional[float] = None
    # The total property
    total: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubscriptionBatchActionResult:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubscriptionBatchActionResult
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubscriptionBatchActionResult()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .subscription_batch_action_item import SubscriptionBatchActionItem

        from .subscription_batch_action_item import SubscriptionBatchActionItem

        fields: dict[str, Callable[[Any], None]] = {
            "failed": lambda n : setattr(self, 'failed', n.get_float_value()),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(SubscriptionBatchActionItem)),
            "skipped": lambda n : setattr(self, 'skipped', n.get_float_value()),
            "succeeded": lambda n : setattr(self, 'succeeded', n.get_float_value()),
            "total": lambda n : setattr(self, 'total', n.get_float_value()),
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
        writer.write_float_value("failed", self.failed)
        writer.write_collection_of_object_values("results", self.results)
        writer.write_float_value("skipped", self.skipped)
        writer.write_float_value("succeeded", self.succeeded)
        writer.write_float_value("total", self.total)
    

