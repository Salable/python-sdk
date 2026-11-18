from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_receipt_detail_schema_data_owner import GetReceiptDetailSchema_data_owner
    from .get_receipt_detail_schema_data_receipt_items import GetReceiptDetailSchema_data_receiptItems

@dataclass
class GetReceiptDetailSchema_data(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The owner property
    owner: Optional[GetReceiptDetailSchema_data_owner] = None
    # The ownerId property
    owner_id: Optional[str] = None
    # The receiptItems property
    receipt_items: Optional[GetReceiptDetailSchema_data_receiptItems] = None
    # The subscriptionId property
    subscription_id: Optional[str] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetReceiptDetailSchema_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetReceiptDetailSchema_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetReceiptDetailSchema_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_receipt_detail_schema_data_owner import GetReceiptDetailSchema_data_owner
        from .get_receipt_detail_schema_data_receipt_items import GetReceiptDetailSchema_data_receiptItems

        from .get_receipt_detail_schema_data_owner import GetReceiptDetailSchema_data_owner
        from .get_receipt_detail_schema_data_receipt_items import GetReceiptDetailSchema_data_receiptItems

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "owner": lambda n : setattr(self, 'owner', n.get_object_value(GetReceiptDetailSchema_data_owner)),
            "ownerId": lambda n : setattr(self, 'owner_id', n.get_str_value()),
            "receiptItems": lambda n : setattr(self, 'receipt_items', n.get_object_value(GetReceiptDetailSchema_data_receiptItems)),
            "subscriptionId": lambda n : setattr(self, 'subscription_id', n.get_str_value()),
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
        writer.write_str_value("organisation", self.organisation)
        writer.write_object_value("owner", self.owner)
        writer.write_str_value("ownerId", self.owner_id)
        writer.write_object_value("receiptItems", self.receipt_items)
        writer.write_str_value("subscriptionId", self.subscription_id)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

