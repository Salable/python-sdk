from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from ....models.line_item_update_flat_rate import LineItemUpdateFlatRate
    from ....models.line_item_update_metered import LineItemUpdateMetered
    from ....models.line_item_update_per_seat import LineItemUpdatePerSeat
    from ....models.line_item_update_token import LineItemUpdateToken

@dataclass
class UpdateLineItemRequestSchema(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes LineItemUpdateFlatRate, LineItemUpdateMetered, LineItemUpdatePerSeat, LineItemUpdateToken
    """
    # Composed type representation for type LineItemUpdateFlatRate
    line_item_update_flat_rate: Optional[LineItemUpdateFlatRate] = None
    # Composed type representation for type LineItemUpdateMetered
    line_item_update_metered: Optional[LineItemUpdateMetered] = None
    # Composed type representation for type LineItemUpdatePerSeat
    line_item_update_per_seat: Optional[LineItemUpdatePerSeat] = None
    # Composed type representation for type LineItemUpdateToken
    line_item_update_token: Optional[LineItemUpdateToken] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateLineItemRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateLineItemRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = UpdateLineItemRequestSchema()
        from ....models.line_item_update_flat_rate import LineItemUpdateFlatRate

        result.line_item_update_flat_rate = LineItemUpdateFlatRate()
        from ....models.line_item_update_metered import LineItemUpdateMetered

        result.line_item_update_metered = LineItemUpdateMetered()
        from ....models.line_item_update_per_seat import LineItemUpdatePerSeat

        result.line_item_update_per_seat = LineItemUpdatePerSeat()
        from ....models.line_item_update_token import LineItemUpdateToken

        result.line_item_update_token = LineItemUpdateToken()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from ....models.line_item_update_flat_rate import LineItemUpdateFlatRate
        from ....models.line_item_update_metered import LineItemUpdateMetered
        from ....models.line_item_update_per_seat import LineItemUpdatePerSeat
        from ....models.line_item_update_token import LineItemUpdateToken

        if self.line_item_update_flat_rate or self.line_item_update_metered or self.line_item_update_per_seat or self.line_item_update_token:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.line_item_update_flat_rate, self.line_item_update_metered, self.line_item_update_per_seat, self.line_item_update_token)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value(None, self.line_item_update_flat_rate, self.line_item_update_metered, self.line_item_update_per_seat, self.line_item_update_token)
    

