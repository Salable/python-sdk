from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .plan_interval import PlanInterval

@dataclass
class PlanFilterOptions(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The currencies property
    currencies: Optional[list[str]] = None
    # The intervals property
    intervals: Optional[list[PlanInterval]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PlanFilterOptions:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PlanFilterOptions
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PlanFilterOptions()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .plan_interval import PlanInterval

        from .plan_interval import PlanInterval

        fields: dict[str, Callable[[Any], None]] = {
            "currencies": lambda n : setattr(self, 'currencies', n.get_collection_of_primitive_values(str)),
            "intervals": lambda n : setattr(self, 'intervals', n.get_collection_of_object_values(PlanInterval)),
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
        writer.write_collection_of_primitive_values("currencies", self.currencies)
        writer.write_collection_of_object_values("intervals", self.intervals)
        writer.write_additional_data_value(self.additional_data)
    

