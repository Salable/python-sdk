from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from ....models.update_line_item_request_schema_flat_rate import UpdateLineItemRequestSchemaFlatRate
    from ....models.update_line_item_request_schema_metered import UpdateLineItemRequestSchemaMetered
    from ....models.update_line_item_request_schema_per_seat import UpdateLineItemRequestSchemaPerSeat
    from ....models.update_line_item_request_schema_token import UpdateLineItemRequestSchemaToken

@dataclass
class UpdateLineItemRequestSchema(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes UpdateLineItemRequestSchemaFlatRate, UpdateLineItemRequestSchemaMetered, UpdateLineItemRequestSchemaPerSeat, UpdateLineItemRequestSchemaToken
    """
    # Composed type representation for type UpdateLineItemRequestSchemaFlatRate
    update_line_item_request_schema_flat_rate: Optional[UpdateLineItemRequestSchemaFlatRate] = None
    # Composed type representation for type UpdateLineItemRequestSchemaMetered
    update_line_item_request_schema_metered: Optional[UpdateLineItemRequestSchemaMetered] = None
    # Composed type representation for type UpdateLineItemRequestSchemaPerSeat
    update_line_item_request_schema_per_seat: Optional[UpdateLineItemRequestSchemaPerSeat] = None
    # Composed type representation for type UpdateLineItemRequestSchemaToken
    update_line_item_request_schema_token: Optional[UpdateLineItemRequestSchemaToken] = None
    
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
        from ....models.update_line_item_request_schema_flat_rate import UpdateLineItemRequestSchemaFlatRate

        result.update_line_item_request_schema_flat_rate = UpdateLineItemRequestSchemaFlatRate()
        from ....models.update_line_item_request_schema_metered import UpdateLineItemRequestSchemaMetered

        result.update_line_item_request_schema_metered = UpdateLineItemRequestSchemaMetered()
        from ....models.update_line_item_request_schema_per_seat import UpdateLineItemRequestSchemaPerSeat

        result.update_line_item_request_schema_per_seat = UpdateLineItemRequestSchemaPerSeat()
        from ....models.update_line_item_request_schema_token import UpdateLineItemRequestSchemaToken

        result.update_line_item_request_schema_token = UpdateLineItemRequestSchemaToken()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from ....models.update_line_item_request_schema_flat_rate import UpdateLineItemRequestSchemaFlatRate
        from ....models.update_line_item_request_schema_metered import UpdateLineItemRequestSchemaMetered
        from ....models.update_line_item_request_schema_per_seat import UpdateLineItemRequestSchemaPerSeat
        from ....models.update_line_item_request_schema_token import UpdateLineItemRequestSchemaToken

        if self.update_line_item_request_schema_flat_rate or self.update_line_item_request_schema_metered or self.update_line_item_request_schema_per_seat or self.update_line_item_request_schema_token:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.update_line_item_request_schema_flat_rate, self.update_line_item_request_schema_metered, self.update_line_item_request_schema_per_seat, self.update_line_item_request_schema_token)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value(None, self.update_line_item_request_schema_flat_rate, self.update_line_item_request_schema_metered, self.update_line_item_request_schema_per_seat, self.update_line_item_request_schema_token)
    

