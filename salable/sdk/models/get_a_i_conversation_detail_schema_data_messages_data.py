from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_a_i_conversation_detail_schema_data_messages_data_status import GetAIConversationDetailSchema_data_messages_data_status

@dataclass
class GetAIConversationDetailSchema_data_messages_data(Parsable):
    # The content property
    content: Optional[str] = None
    # The conversationId property
    conversation_id: Optional[str] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The role property
    role: Optional[str] = None
    # The status property
    status: Optional[GetAIConversationDetailSchema_data_messages_data_status] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetAIConversationDetailSchema_data_messages_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetAIConversationDetailSchema_data_messages_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetAIConversationDetailSchema_data_messages_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_a_i_conversation_detail_schema_data_messages_data_status import GetAIConversationDetailSchema_data_messages_data_status

        from .get_a_i_conversation_detail_schema_data_messages_data_status import GetAIConversationDetailSchema_data_messages_data_status

        fields: dict[str, Callable[[Any], None]] = {
            "content": lambda n : setattr(self, 'content', n.get_str_value()),
            "conversationId": lambda n : setattr(self, 'conversation_id', n.get_str_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "role": lambda n : setattr(self, 'role', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_object_value(GetAIConversationDetailSchema_data_messages_data_status)),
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
        writer.write_str_value("content", self.content)
        writer.write_str_value("conversationId", self.conversation_id)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_str_value("role", self.role)
        writer.write_object_value("status", self.status)
    

