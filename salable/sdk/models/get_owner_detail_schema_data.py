from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_owner_detail_schema_data_carts import GetOwnerDetailSchema_data_carts
    from .get_owner_detail_schema_data_groups import GetOwnerDetailSchema_data_groups
    from .get_owner_detail_schema_data_receipts import GetOwnerDetailSchema_data_receipts
    from .get_owner_detail_schema_data_subscriptions import GetOwnerDetailSchema_data_subscriptions

@dataclass
class GetOwnerDetailSchema_data(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The carts property
    carts: Optional[GetOwnerDetailSchema_data_carts] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The emailAddress property
    email_address: Optional[str] = None
    # The groups property
    groups: Optional[GetOwnerDetailSchema_data_groups] = None
    # The id property
    id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The receipts property
    receipts: Optional[GetOwnerDetailSchema_data_receipts] = None
    # The stripeCustomerId property
    stripe_customer_id: Optional[str] = None
    # The subscriptions property
    subscriptions: Optional[GetOwnerDetailSchema_data_subscriptions] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    # The value property
    value: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetOwnerDetailSchema_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetOwnerDetailSchema_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetOwnerDetailSchema_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_owner_detail_schema_data_carts import GetOwnerDetailSchema_data_carts
        from .get_owner_detail_schema_data_groups import GetOwnerDetailSchema_data_groups
        from .get_owner_detail_schema_data_receipts import GetOwnerDetailSchema_data_receipts
        from .get_owner_detail_schema_data_subscriptions import GetOwnerDetailSchema_data_subscriptions

        from .get_owner_detail_schema_data_carts import GetOwnerDetailSchema_data_carts
        from .get_owner_detail_schema_data_groups import GetOwnerDetailSchema_data_groups
        from .get_owner_detail_schema_data_receipts import GetOwnerDetailSchema_data_receipts
        from .get_owner_detail_schema_data_subscriptions import GetOwnerDetailSchema_data_subscriptions

        fields: dict[str, Callable[[Any], None]] = {
            "carts": lambda n : setattr(self, 'carts', n.get_object_value(GetOwnerDetailSchema_data_carts)),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "emailAddress": lambda n : setattr(self, 'email_address', n.get_str_value()),
            "groups": lambda n : setattr(self, 'groups', n.get_object_value(GetOwnerDetailSchema_data_groups)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "receipts": lambda n : setattr(self, 'receipts', n.get_object_value(GetOwnerDetailSchema_data_receipts)),
            "stripeCustomerId": lambda n : setattr(self, 'stripe_customer_id', n.get_str_value()),
            "subscriptions": lambda n : setattr(self, 'subscriptions', n.get_object_value(GetOwnerDetailSchema_data_subscriptions)),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_str_value()),
            "value": lambda n : setattr(self, 'value', n.get_str_value()),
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
        writer.write_object_value("carts", self.carts)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("emailAddress", self.email_address)
        writer.write_object_value("groups", self.groups)
        writer.write_str_value("id", self.id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_object_value("receipts", self.receipts)
        writer.write_str_value("stripeCustomerId", self.stripe_customer_id)
        writer.write_object_value("subscriptions", self.subscriptions)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_str_value("value", self.value)
        writer.write_additional_data_value(self.additional_data)
    

