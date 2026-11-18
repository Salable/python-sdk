from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_invoices_schema_data_lines_data_plan_metadata import GetSubscriptionInvoicesSchema_data_lines_data_plan_metadata

@dataclass
class GetSubscriptionInvoicesSchema_data_lines_data_plan(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The active property
    active: Optional[bool] = None
    # The amount property
    amount: Optional[int] = None
    # The amount_decimal property
    amount_decimal: Optional[str] = None
    # The billing_scheme property
    billing_scheme: Optional[str] = None
    # The created property
    created: Optional[int] = None
    # The currency property
    currency: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The interval property
    interval: Optional[str] = None
    # The interval_count property
    interval_count: Optional[int] = None
    # The livemode property
    livemode: Optional[bool] = None
    # The metadata property
    metadata: Optional[GetSubscriptionInvoicesSchema_data_lines_data_plan_metadata] = None
    # The nickname property
    nickname: Optional[str] = None
    # The object property
    object: Optional[str] = None
    # The product property
    product: Optional[str] = None
    # The usage_type property
    usage_type: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionInvoicesSchema_data_lines_data_plan:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionInvoicesSchema_data_lines_data_plan
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionInvoicesSchema_data_lines_data_plan()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_invoices_schema_data_lines_data_plan_metadata import GetSubscriptionInvoicesSchema_data_lines_data_plan_metadata

        from .get_subscription_invoices_schema_data_lines_data_plan_metadata import GetSubscriptionInvoicesSchema_data_lines_data_plan_metadata

        fields: dict[str, Callable[[Any], None]] = {
            "active": lambda n : setattr(self, 'active', n.get_bool_value()),
            "amount": lambda n : setattr(self, 'amount', n.get_int_value()),
            "amount_decimal": lambda n : setattr(self, 'amount_decimal', n.get_str_value()),
            "billing_scheme": lambda n : setattr(self, 'billing_scheme', n.get_str_value()),
            "created": lambda n : setattr(self, 'created', n.get_int_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "interval": lambda n : setattr(self, 'interval', n.get_str_value()),
            "interval_count": lambda n : setattr(self, 'interval_count', n.get_int_value()),
            "livemode": lambda n : setattr(self, 'livemode', n.get_bool_value()),
            "metadata": lambda n : setattr(self, 'metadata', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_plan_metadata)),
            "nickname": lambda n : setattr(self, 'nickname', n.get_str_value()),
            "object": lambda n : setattr(self, 'object', n.get_str_value()),
            "product": lambda n : setattr(self, 'product', n.get_str_value()),
            "usage_type": lambda n : setattr(self, 'usage_type', n.get_str_value()),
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
        writer.write_int_value("amount", self.amount)
        writer.write_str_value("amount_decimal", self.amount_decimal)
        writer.write_str_value("billing_scheme", self.billing_scheme)
        writer.write_int_value("created", self.created)
        writer.write_str_value("currency", self.currency)
        writer.write_str_value("id", self.id)
        writer.write_str_value("interval", self.interval)
        writer.write_int_value("interval_count", self.interval_count)
        writer.write_bool_value("livemode", self.livemode)
        writer.write_object_value("metadata", self.metadata)
        writer.write_str_value("nickname", self.nickname)
        writer.write_str_value("object", self.object)
        writer.write_str_value("product", self.product)
        writer.write_str_value("usage_type", self.usage_type)
        writer.write_additional_data_value(self.additional_data)
    

