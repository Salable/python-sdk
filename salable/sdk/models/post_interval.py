from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .post_interval_member1 import Post_intervalMember1

@dataclass
class Post_interval(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes Post_intervalMember1, str
    """
    # Composed type representation for type Post_intervalMember1
    post_interval_member1: Optional[Post_intervalMember1] = None
    # Composed type representation for type str
    string: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> Post_interval:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: Post_interval
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = Post_interval()
        if string_value := parse_node.get_str_value():
            result.string = string_value
        else:
            from .post_interval_member1 import Post_intervalMember1

            result.post_interval_member1 = Post_intervalMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .post_interval_member1 import Post_intervalMember1

        if self.post_interval_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.post_interval_member1)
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
            writer.write_object_value(None, self.post_interval_member1)
    

