from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from ....models.update_line_item_request_schema_member1 import UpdateLineItemRequestSchemaMember1
    from ....models.update_line_item_request_schema_member2 import UpdateLineItemRequestSchemaMember2
    from ....models.update_line_item_request_schema_member3 import UpdateLineItemRequestSchemaMember3
    from ....models.update_line_item_request_schema_member4 import UpdateLineItemRequestSchemaMember4

@dataclass
class UpdateLineItemRequestSchema(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes UpdateLineItemRequestSchemaMember1, UpdateLineItemRequestSchemaMember2, UpdateLineItemRequestSchemaMember3, UpdateLineItemRequestSchemaMember4
    """
    # Composed type representation for type UpdateLineItemRequestSchemaMember1
    update_line_item_request_schema_member1: Optional[UpdateLineItemRequestSchemaMember1] = None
    # Composed type representation for type UpdateLineItemRequestSchemaMember2
    update_line_item_request_schema_member2: Optional[UpdateLineItemRequestSchemaMember2] = None
    # Composed type representation for type UpdateLineItemRequestSchemaMember3
    update_line_item_request_schema_member3: Optional[UpdateLineItemRequestSchemaMember3] = None
    # Composed type representation for type UpdateLineItemRequestSchemaMember4
    update_line_item_request_schema_member4: Optional[UpdateLineItemRequestSchemaMember4] = None
    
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
        from ....models.update_line_item_request_schema_member1 import UpdateLineItemRequestSchemaMember1

        result.update_line_item_request_schema_member1 = UpdateLineItemRequestSchemaMember1()
        from ....models.update_line_item_request_schema_member2 import UpdateLineItemRequestSchemaMember2

        result.update_line_item_request_schema_member2 = UpdateLineItemRequestSchemaMember2()
        from ....models.update_line_item_request_schema_member3 import UpdateLineItemRequestSchemaMember3

        result.update_line_item_request_schema_member3 = UpdateLineItemRequestSchemaMember3()
        from ....models.update_line_item_request_schema_member4 import UpdateLineItemRequestSchemaMember4

        result.update_line_item_request_schema_member4 = UpdateLineItemRequestSchemaMember4()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from ....models.update_line_item_request_schema_member1 import UpdateLineItemRequestSchemaMember1
        from ....models.update_line_item_request_schema_member2 import UpdateLineItemRequestSchemaMember2
        from ....models.update_line_item_request_schema_member3 import UpdateLineItemRequestSchemaMember3
        from ....models.update_line_item_request_schema_member4 import UpdateLineItemRequestSchemaMember4

        if self.update_line_item_request_schema_member1 or self.update_line_item_request_schema_member2 or self.update_line_item_request_schema_member3 or self.update_line_item_request_schema_member4:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.update_line_item_request_schema_member1, self.update_line_item_request_schema_member2, self.update_line_item_request_schema_member3, self.update_line_item_request_schema_member4)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value(None, self.update_line_item_request_schema_member1, self.update_line_item_request_schema_member2, self.update_line_item_request_schema_member3, self.update_line_item_request_schema_member4)
    

