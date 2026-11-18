from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_plan_list_schema_data import GetPlanListSchema_data
    from .get_plan_list_schema_filter_options import GetPlanListSchema_filterOptions

@dataclass
class GetPlanListSchema(Parsable):
    # The data property
    data: Optional[list[GetPlanListSchema_data]] = None
    # The filterOptions property
    filter_options: Optional[GetPlanListSchema_filterOptions] = None
    # The hasMore property
    has_more: Optional[bool] = None
    # The nextCursor property
    next_cursor: Optional[str] = None
    # The previousCursor property
    previous_cursor: Optional[str] = None
    # The type property
    type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetPlanListSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetPlanListSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetPlanListSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_plan_list_schema_data import GetPlanListSchema_data
        from .get_plan_list_schema_filter_options import GetPlanListSchema_filterOptions

        from .get_plan_list_schema_data import GetPlanListSchema_data
        from .get_plan_list_schema_filter_options import GetPlanListSchema_filterOptions

        fields: dict[str, Callable[[Any], None]] = {
            "data": lambda n : setattr(self, 'data', n.get_collection_of_object_values(GetPlanListSchema_data)),
            "filterOptions": lambda n : setattr(self, 'filter_options', n.get_object_value(GetPlanListSchema_filterOptions)),
            "hasMore": lambda n : setattr(self, 'has_more', n.get_bool_value()),
            "nextCursor": lambda n : setattr(self, 'next_cursor', n.get_str_value()),
            "previousCursor": lambda n : setattr(self, 'previous_cursor', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_str_value()),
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
        writer.write_collection_of_object_values("data", self.data)
        writer.write_object_value("filterOptions", self.filter_options)
        writer.write_bool_value("hasMore", self.has_more)
        writer.write_str_value("nextCursor", self.next_cursor)
        writer.write_str_value("previousCursor", self.previous_cursor)
        writer.write_str_value("type", self.type)
    

