from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_cart_detail_schema_data_cart_items_data_plan import GetCartDetailSchema_data_cartItems_data_plan

@dataclass
class GetCartDetailSchema_data_cartItems_data(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The cartId property
    cart_id: Optional[str] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The granteeId property
    grantee_id: Optional[str] = None
    # The groupId property
    group_id: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The plan property
    plan: Optional[GetCartDetailSchema_data_cartItems_data_plan] = None
    # The planId property
    plan_id: Optional[str] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetCartDetailSchema_data_cartItems_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetCartDetailSchema_data_cartItems_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetCartDetailSchema_data_cartItems_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_cart_detail_schema_data_cart_items_data_plan import GetCartDetailSchema_data_cartItems_data_plan

        from .get_cart_detail_schema_data_cart_items_data_plan import GetCartDetailSchema_data_cartItems_data_plan

        fields: dict[str, Callable[[Any], None]] = {
            "cartId": lambda n : setattr(self, 'cart_id', n.get_str_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "granteeId": lambda n : setattr(self, 'grantee_id', n.get_str_value()),
            "groupId": lambda n : setattr(self, 'group_id', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "plan": lambda n : setattr(self, 'plan', n.get_object_value(GetCartDetailSchema_data_cartItems_data_plan)),
            "planId": lambda n : setattr(self, 'plan_id', n.get_str_value()),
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
        writer.write_str_value("cartId", self.cart_id)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("granteeId", self.grantee_id)
        writer.write_str_value("groupId", self.group_id)
        writer.write_str_value("id", self.id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_object_value("plan", self.plan)
        writer.write_str_value("planId", self.plan_id)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

