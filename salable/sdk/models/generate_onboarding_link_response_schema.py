from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .generate_onboarding_link_response_schema_data import GenerateOnboardingLinkResponseSchema_data

@dataclass
class GenerateOnboardingLinkResponseSchema(Parsable):
    # The data property
    data: Optional[GenerateOnboardingLinkResponseSchema_data] = None
    # The type property
    type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GenerateOnboardingLinkResponseSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GenerateOnboardingLinkResponseSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GenerateOnboardingLinkResponseSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .generate_onboarding_link_response_schema_data import GenerateOnboardingLinkResponseSchema_data

        from .generate_onboarding_link_response_schema_data import GenerateOnboardingLinkResponseSchema_data

        fields: dict[str, Callable[[Any], None]] = {
            "data": lambda n : setattr(self, 'data', n.get_object_value(GenerateOnboardingLinkResponseSchema_data)),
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
        writer.write_object_value("data", self.data)
        writer.write_str_value("type", self.type)
    

