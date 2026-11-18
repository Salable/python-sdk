from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

@dataclass
class SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_lineItem_meter(Parsable):
    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The name property
    name: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The slug property
    slug: Optional[str] = None
    # The stripeMeterId property
    stripe_meter_id: Optional[str] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_lineItem_meter:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_lineItem_meter
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubscriptionPlansGetResponse_data_subscriptionPlanLineItems_data_lineItem_meter()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "slug": lambda n : setattr(self, 'slug', n.get_str_value()),
            "stripeMeterId": lambda n : setattr(self, 'stripe_meter_id', n.get_str_value()),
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
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_str_value("name", self.name)
        writer.write_str_value("organisation", self.organisation)
        writer.write_str_value("slug", self.slug)
        writer.write_str_value("stripeMeterId", self.stripe_meter_id)
        writer.write_str_value("updatedAt", self.updated_at)
    

