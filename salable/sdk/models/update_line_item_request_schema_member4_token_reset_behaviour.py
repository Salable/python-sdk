from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_line_item_request_schema_member4_token_reset_behaviour_member1 import UpdateLineItemRequestSchemaMember4_tokenResetBehaviourMember1

@dataclass
class UpdateLineItemRequestSchemaMember4_tokenResetBehaviour(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes str, UpdateLineItemRequestSchemaMember4_tokenResetBehaviourMember1
    """
    # Composed type representation for type str
    string: Optional[str] = None
    # Composed type representation for type UpdateLineItemRequestSchemaMember4_tokenResetBehaviourMember1
    update_line_item_request_schema_member4_token_reset_behaviour_member1: Optional[UpdateLineItemRequestSchemaMember4_tokenResetBehaviourMember1] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateLineItemRequestSchemaMember4_tokenResetBehaviour:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateLineItemRequestSchemaMember4_tokenResetBehaviour
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = UpdateLineItemRequestSchemaMember4_tokenResetBehaviour()
        if string_value := parse_node.get_str_value():
            result.string = string_value
        else:
            from .update_line_item_request_schema_member4_token_reset_behaviour_member1 import UpdateLineItemRequestSchemaMember4_tokenResetBehaviourMember1

            result.update_line_item_request_schema_member4_token_reset_behaviour_member1 = UpdateLineItemRequestSchemaMember4_tokenResetBehaviourMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_line_item_request_schema_member4_token_reset_behaviour_member1 import UpdateLineItemRequestSchemaMember4_tokenResetBehaviourMember1

        if self.update_line_item_request_schema_member4_token_reset_behaviour_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.update_line_item_request_schema_member4_token_reset_behaviour_member1)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        if self.string:
            writer.write_str_value(None, self.string)
        else:
            writer.write_object_value(None, self.update_line_item_request_schema_member4_token_reset_behaviour_member1)
    

