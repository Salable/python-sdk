from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_invoices_schema_data_lines_data_parent_subscription_item_details_proration_details_credited_items import GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details_credited_items

@dataclass
class GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The credited_items property
    credited_items: Optional[GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details_credited_items] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_invoices_schema_data_lines_data_parent_subscription_item_details_proration_details_credited_items import GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details_credited_items

        from .get_subscription_invoices_schema_data_lines_data_parent_subscription_item_details_proration_details_credited_items import GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details_credited_items

        fields: dict[str, Callable[[Any], None]] = {
            "credited_items": lambda n : setattr(self, 'credited_items', n.get_object_value(GetSubscriptionInvoicesSchema_data_lines_data_parent_subscription_item_details_proration_details_credited_items)),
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
        writer.write_object_value("credited_items", self.credited_items)
        writer.write_additional_data_value(self.additional_data)
    

