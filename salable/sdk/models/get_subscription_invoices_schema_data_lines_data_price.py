from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_invoices_schema_data_lines_data_price_metadata import GetSubscriptionInvoicesSchema_data_lines_data_price_metadata
    from .get_subscription_invoices_schema_data_lines_data_price_recurring import GetSubscriptionInvoicesSchema_data_lines_data_price_recurring

@dataclass
class GetSubscriptionInvoicesSchema_data_lines_data_price(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The active property
    active: Optional[bool] = None
    # The billing_scheme property
    billing_scheme: Optional[str] = None
    # The created property
    created: Optional[int] = None
    # The currency property
    currency: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The livemode property
    livemode: Optional[bool] = None
    # The metadata property
    metadata: Optional[GetSubscriptionInvoicesSchema_data_lines_data_price_metadata] = None
    # The nickname property
    nickname: Optional[str] = None
    # The object property
    object: Optional[str] = None
    # The product property
    product: Optional[str] = None
    # The recurring property
    recurring: Optional[GetSubscriptionInvoicesSchema_data_lines_data_price_recurring] = None
    # The tax_behavior property
    tax_behavior: Optional[str] = None
    # The type property
    type: Optional[str] = None
    # The unit_amount property
    unit_amount: Optional[int] = None
    # The unit_amount_decimal property
    unit_amount_decimal: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionInvoicesSchema_data_lines_data_price:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionInvoicesSchema_data_lines_data_price
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionInvoicesSchema_data_lines_data_price()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_invoices_schema_data_lines_data_price_metadata import GetSubscriptionInvoicesSchema_data_lines_data_price_metadata
        from .get_subscription_invoices_schema_data_lines_data_price_recurring import GetSubscriptionInvoicesSchema_data_lines_data_price_recurring

        from .get_subscription_invoices_schema_data_lines_data_price_metadata import GetSubscriptionInvoicesSchema_data_lines_data_price_metadata
        from .get_subscription_invoices_schema_data_lines_data_price_recurring import GetSubscriptionInvoicesSchema_data_lines_data_price_recurring

        fields: dict[str, Callable[[Any], None]] = {
            "active": lambda n : setattr(self, 'active', n.get_bool_value()),
            "billing_scheme": lambda n : setattr(self, 'billing_scheme', n.get_str_value()),
            "created": lambda n : setattr(self, 'created', n.get_int_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "livemode": lambda n : setattr(self, 'livemode', n.get_bool_value()),
            "metadata": lambda n : setattr(self, 'metadata', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_price_metadata)),
            "nickname": lambda n : setattr(self, 'nickname', n.get_str_value()),
            "object": lambda n : setattr(self, 'object', n.get_str_value()),
            "product": lambda n : setattr(self, 'product', n.get_str_value()),
            "recurring": lambda n : setattr(self, 'recurring', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_price_recurring)),
            "tax_behavior": lambda n : setattr(self, 'tax_behavior', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_str_value()),
            "unit_amount": lambda n : setattr(self, 'unit_amount', n.get_int_value()),
            "unit_amount_decimal": lambda n : setattr(self, 'unit_amount_decimal', n.get_str_value()),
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
        writer.write_bool_value("active", self.active)
        writer.write_str_value("billing_scheme", self.billing_scheme)
        writer.write_int_value("created", self.created)
        writer.write_str_value("currency", self.currency)
        writer.write_str_value("id", self.id)
        writer.write_bool_value("livemode", self.livemode)
        writer.write_object_value("metadata", self.metadata)
        writer.write_str_value("nickname", self.nickname)
        writer.write_str_value("object", self.object)
        writer.write_str_value("product", self.product)
        writer.write_object_value("recurring", self.recurring)
        writer.write_str_value("tax_behavior", self.tax_behavior)
        writer.write_str_value("type", self.type)
        writer.write_int_value("unit_amount", self.unit_amount)
        writer.write_str_value("unit_amount_decimal", self.unit_amount_decimal)
        writer.write_additional_data_value(self.additional_data)
    

