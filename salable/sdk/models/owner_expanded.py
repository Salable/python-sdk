from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .cart_child_list import CartChildList
    from .group_child_list import GroupChildList
    from .receipt_child_list import ReceiptChildList
    from .subscription_child_list import SubscriptionChildList

@dataclass
class OwnerExpanded(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The carts property
    carts: Optional[CartChildList] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The emailAddress property
    email_address: Optional[str] = None
    # The groups property
    groups: Optional[GroupChildList] = None
    # The id property
    id: Optional[str] = None
    # The name property
    name: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The receipts property
    receipts: Optional[ReceiptChildList] = None
    # The stripeCustomerId property
    stripe_customer_id: Optional[str] = None
    # The subscriptions property
    subscriptions: Optional[SubscriptionChildList] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    # The value property
    value: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> OwnerExpanded:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: OwnerExpanded
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return OwnerExpanded()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .cart_child_list import CartChildList
        from .group_child_list import GroupChildList
        from .receipt_child_list import ReceiptChildList
        from .subscription_child_list import SubscriptionChildList

        from .cart_child_list import CartChildList
        from .group_child_list import GroupChildList
        from .receipt_child_list import ReceiptChildList
        from .subscription_child_list import SubscriptionChildList

        fields: dict[str, Callable[[Any], None]] = {
            "carts": lambda n : setattr(self, 'carts', n.get_object_value(CartChildList)),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "emailAddress": lambda n : setattr(self, 'email_address', n.get_str_value()),
            "groups": lambda n : setattr(self, 'groups', n.get_object_value(GroupChildList)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "receipts": lambda n : setattr(self, 'receipts', n.get_object_value(ReceiptChildList)),
            "stripeCustomerId": lambda n : setattr(self, 'stripe_customer_id', n.get_str_value()),
            "subscriptions": lambda n : setattr(self, 'subscriptions', n.get_object_value(SubscriptionChildList)),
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
        writer.write_str_value("name", self.name)
        writer.write_str_value("organisation", self.organisation)
        writer.write_object_value("receipts", self.receipts)
        writer.write_str_value("stripeCustomerId", self.stripe_customer_id)
        writer.write_object_value("subscriptions", self.subscriptions)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_str_value("value", self.value)
        writer.write_additional_data_value(self.additional_data)
    

