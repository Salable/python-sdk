from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_invoices_schema_data_lines_data import GetSubscriptionInvoicesSchema_data_lines_data

@dataclass
class GetSubscriptionInvoicesSchema_data_lines(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The data property
    data: Optional[list[GetSubscriptionInvoicesSchema_data_lines_data]] = None
    # The has_more property
    has_more: Optional[bool] = None
    # The object property
    object: Optional[str] = None
    # The total_count property
    total_count: Optional[int] = None
    # The url property
    url: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionInvoicesSchema_data_lines:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionInvoicesSchema_data_lines
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionInvoicesSchema_data_lines()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_invoices_schema_data_lines_data import GetSubscriptionInvoicesSchema_data_lines_data

        from .get_subscription_invoices_schema_data_lines_data import GetSubscriptionInvoicesSchema_data_lines_data

        fields: dict[str, Callable[[Any], None]] = {
            "data": lambda n : setattr(self, 'data', n.get_collection_of_object_values(GetSubscriptionInvoicesSchema_data_lines_data)),
            "has_more": lambda n : setattr(self, 'has_more', n.get_bool_value()),
            "object": lambda n : setattr(self, 'object', n.get_str_value()),
            "total_count": lambda n : setattr(self, 'total_count', n.get_int_value()),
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
        writer.write_collection_of_object_values("data", self.data)
        writer.write_bool_value("has_more", self.has_more)
        writer.write_str_value("object", self.object)
        writer.write_int_value("total_count", self.total_count)
        writer.write_str_value("url", self.url)
        writer.write_additional_data_value(self.additional_data)
    

