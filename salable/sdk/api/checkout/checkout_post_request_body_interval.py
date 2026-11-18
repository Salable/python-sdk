from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .checkout_post_request_body_interval_member1 import CheckoutPostRequestBody_intervalMember1

@dataclass
class CheckoutPostRequestBody_interval(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes CheckoutPostRequestBody_intervalMember1, str
    """
    # Composed type representation for type CheckoutPostRequestBody_intervalMember1
    checkout_post_request_body_interval_member1: Optional[CheckoutPostRequestBody_intervalMember1] = None
    # Composed type representation for type str
    string: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CheckoutPostRequestBody_interval:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CheckoutPostRequestBody_interval
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = CheckoutPostRequestBody_interval()
        if string_value := parse_node.get_str_value():
            result.string = string_value
        else:
            from .checkout_post_request_body_interval_member1 import CheckoutPostRequestBody_intervalMember1

            result.checkout_post_request_body_interval_member1 = CheckoutPostRequestBody_intervalMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .checkout_post_request_body_interval_member1 import CheckoutPostRequestBody_intervalMember1

        if self.checkout_post_request_body_interval_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.checkout_post_request_body_interval_member1)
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
            writer.write_object_value(None, self.checkout_post_request_body_interval_member1)
    

