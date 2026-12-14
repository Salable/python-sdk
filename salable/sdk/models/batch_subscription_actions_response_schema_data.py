from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .batch_subscription_actions_response_schema_data_result import BatchSubscriptionActionsResponseSchemaDataResult

@dataclass
class BatchSubscriptionActionsResponseSchemaData(Parsable):
    # The failed property
    failed: Optional[float] = None
    # The results property
    results: Optional[list[BatchSubscriptionActionsResponseSchemaDataResult]] = None
    # The skipped property
    skipped: Optional[float] = None
    # The succeeded property
    succeeded: Optional[float] = None
    # The total property
    total: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> BatchSubscriptionActionsResponseSchemaData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: BatchSubscriptionActionsResponseSchemaData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return BatchSubscriptionActionsResponseSchemaData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .batch_subscription_actions_response_schema_data_result import BatchSubscriptionActionsResponseSchemaDataResult

        from .batch_subscription_actions_response_schema_data_result import BatchSubscriptionActionsResponseSchemaDataResult

        fields: dict[str, Callable[[Any], None]] = {
            "failed": lambda n : setattr(self, 'failed', n.get_float_value()),
            "results": lambda n : setattr(self, 'results', n.get_collection_of_object_values(BatchSubscriptionActionsResponseSchemaDataResult)),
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
    

