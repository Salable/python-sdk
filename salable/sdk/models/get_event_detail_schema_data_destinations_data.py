from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_event_detail_schema_data_destinations_data_webhook import GetEventDetailSchema_data_destinations_data_webhook

@dataclass
class GetEventDetailSchema_data_destinations_data(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The createdAt property
    created_at: Optional[str] = None
    # The eventId property
    event_id: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    # The webhook property
    webhook: Optional[GetEventDetailSchema_data_destinations_data_webhook] = None
    # The webhookId property
    webhook_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetEventDetailSchema_data_destinations_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetEventDetailSchema_data_destinations_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetEventDetailSchema_data_destinations_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_event_detail_schema_data_destinations_data_webhook import GetEventDetailSchema_data_destinations_data_webhook

        from .get_event_detail_schema_data_destinations_data_webhook import GetEventDetailSchema_data_destinations_data_webhook

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "eventId": lambda n : setattr(self, 'event_id', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_str_value()),
            "webhook": lambda n : setattr(self, 'webhook', n.get_object_value(GetEventDetailSchema_data_destinations_data_webhook)),
            "webhookId": lambda n : setattr(self, 'webhook_id', n.get_str_value()),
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
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("eventId", self.event_id)
        writer.write_str_value("id", self.id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_object_value("webhook", self.webhook)
        writer.write_str_value("webhookId", self.webhook_id)
        writer.write_additional_data_value(self.additional_data)
    

