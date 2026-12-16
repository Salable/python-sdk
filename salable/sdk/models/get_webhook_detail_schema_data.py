from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_webhook_detail_schema_data_destinations_list import GetWebhookDetailSchemaDataDestinationsList
    from .get_webhook_detail_schema_data_event_types_list import GetWebhookDetailSchemaDataEventTypesList

@dataclass
class GetWebhookDetailSchemaData(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The createdAt property
    created_at: Optional[str] = None
    # The description property
    description: Optional[str] = None
    # The destinations property
    destinations: Optional[GetWebhookDetailSchemaDataDestinationsList] = None
    # The disabledAt property
    disabled_at: Optional[str] = None
    # The eventTypes property
    event_types: Optional[GetWebhookDetailSchemaDataEventTypesList] = None
    # The id property
    id: Optional[str] = None
    # The name property
    name: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    # The url property
    url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetWebhookDetailSchemaData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetWebhookDetailSchemaData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetWebhookDetailSchemaData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_webhook_detail_schema_data_destinations_list import GetWebhookDetailSchemaDataDestinationsList
        from .get_webhook_detail_schema_data_event_types_list import GetWebhookDetailSchemaDataEventTypesList

        from .get_webhook_detail_schema_data_destinations_list import GetWebhookDetailSchemaDataDestinationsList
        from .get_webhook_detail_schema_data_event_types_list import GetWebhookDetailSchemaDataEventTypesList

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "destinations": lambda n : setattr(self, 'destinations', n.get_object_value(GetWebhookDetailSchemaDataDestinationsList)),
            "disabledAt": lambda n : setattr(self, 'disabled_at', n.get_str_value()),
            "eventTypes": lambda n : setattr(self, 'event_types', n.get_object_value(GetWebhookDetailSchemaDataEventTypesList)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_str_value()),
            "url": lambda n : setattr(self, 'url', n.get_str_value()),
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
        writer.write_str_value("description", self.description)
        writer.write_object_value("destinations", self.destinations)
        writer.write_str_value("disabledAt", self.disabled_at)
        writer.write_object_value("eventTypes", self.event_types)
        writer.write_str_value("id", self.id)
        writer.write_str_value("name", self.name)
        writer.write_str_value("organisation", self.organisation)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_str_value("url", self.url)
        writer.write_additional_data_value(self.additional_data)
    

