from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_webhook_request_schema_events import UpdateWebhookRequestSchema_events

@dataclass
class UpdateWebhookRequestSchema(Parsable):
    # The description property
    description: Optional[str] = None
    # When true, new events are dropped until the webhook is enabled; dropped events are not replayed.
    disabled: Optional[bool] = None
    # The events property
    events: Optional[list[UpdateWebhookRequestSchema_events]] = None
    # The name property
    name: Optional[str] = None
    # The url property
    url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateWebhookRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateWebhookRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateWebhookRequestSchema()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_webhook_request_schema_events import UpdateWebhookRequestSchema_events

        from .update_webhook_request_schema_events import UpdateWebhookRequestSchema_events

        fields: dict[str, Callable[[Any], None]] = {
            "description": lambda n : setattr(self, 'description', n.get_str_value()),
            "disabled": lambda n : setattr(self, 'disabled', n.get_bool_value()),
            "events": lambda n : setattr(self, 'events', n.get_collection_of_enum_values(UpdateWebhookRequestSchema_events)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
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
        writer.write_str_value("description", self.description)
        writer.write_bool_value("disabled", self.disabled)
        writer.write_collection_of_enum_values("events", self.events)
        writer.write_str_value("name", self.name)
        writer.write_str_value("url", self.url)
    

