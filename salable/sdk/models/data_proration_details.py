from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .proration_details_credited_items import ProrationDetailsCreditedItems

@dataclass
class DataProrationDetails(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The credited_items property
    credited_items: Optional[ProrationDetailsCreditedItems] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> DataProrationDetails:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: DataProrationDetails
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return DataProrationDetails()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .proration_details_credited_items import ProrationDetailsCreditedItems

        from .proration_details_credited_items import ProrationDetailsCreditedItems

        fields: dict[str, Callable[[Any], None]] = {
            "credited_items": lambda n : setattr(self, 'credited_items', n.get_object_value(ProrationDetailsCreditedItems)),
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
        writer.write_object_value("credited_items", self.credited_items)
        writer.write_additional_data_value(self.additional_data)
    

