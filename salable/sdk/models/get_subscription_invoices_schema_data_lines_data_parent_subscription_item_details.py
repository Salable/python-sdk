from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_invoices_schema_data_lines_data_parent_subscription_item_details_proration_details import GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details

@dataclass
class GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The invoice_item property
    invoice_item: Optional[str] = None
    # The proration property
    proration: Optional[bool] = None
    # The proration_details property
    proration_details: Optional[GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details] = None
    # The subscription property
    subscription: Optional[str] = None
    # The subscription_item property
    subscription_item: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_invoices_schema_data_lines_data_parent_subscription_item_details_proration_details import GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details

        from .get_subscription_invoices_schema_data_lines_data_parent_subscription_item_details_proration_details import GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details

        fields: dict[str, Callable[[Any], None]] = {
            "invoice_item": lambda n : setattr(self, 'invoice_item', n.get_str_value()),
            "proration": lambda n : setattr(self, 'proration', n.get_bool_value()),
            "proration_details": lambda n : setattr(self, 'proration_details', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details)),
            "subscription": lambda n : setattr(self, 'subscription', n.get_str_value()),
            "subscription_item": lambda n : setattr(self, 'subscription_item', n.get_str_value()),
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
        writer.write_str_value("invoice_item", self.invoice_item)
        writer.write_bool_value("proration", self.proration)
        writer.write_object_value("proration_details", self.proration_details)
        writer.write_str_value("subscription", self.subscription)
        writer.write_str_value("subscription_item", self.subscription_item)
        writer.write_additional_data_value(self.additional_data)
    

