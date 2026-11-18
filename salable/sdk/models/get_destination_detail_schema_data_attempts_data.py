from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class GetDestinationDetailSchema_data_attempts_data(Parsable):
    # The attempt property
    attempt: Optional[int] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The destinationId property
    destination_id: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The message property
    message: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The responseCode property
    response_code: Optional[int] = None
    # The responseReceived property
    response_received: Optional[bool] = None
    # The scheduledAt property
    scheduled_at: Optional[str] = None
    # The sentCount property
    sent_count: Optional[int] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetDestinationDetailSchema_data_attempts_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetDestinationDetailSchema_data_attempts_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetDestinationDetailSchema_data_attempts_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "attempt": lambda n : setattr(self, 'attempt', n.get_int_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "destinationId": lambda n : setattr(self, 'destination_id', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "message": lambda n : setattr(self, 'message', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "responseCode": lambda n : setattr(self, 'response_code', n.get_int_value()),
            "responseReceived": lambda n : setattr(self, 'response_received', n.get_bool_value()),
            "scheduledAt": lambda n : setattr(self, 'scheduled_at', n.get_str_value()),
            "sentCount": lambda n : setattr(self, 'sent_count', n.get_int_value()),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_str_value()),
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
        writer.write_int_value("attempt", self.attempt)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("destinationId", self.destination_id)
        writer.write_str_value("id", self.id)
        writer.write_str_value("message", self.message)
        writer.write_str_value("organisation", self.organisation)
        writer.write_int_value("responseCode", self.response_code)
        writer.write_bool_value("responseReceived", self.response_received)
        writer.write_str_value("scheduledAt", self.scheduled_at)
        writer.write_int_value("sentCount", self.sent_count)
        writer.write_str_value("updatedAt", self.updated_at)
    

