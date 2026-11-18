from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .save_plan_response_schema_data_line_items_prices_currency_options import SavePlanResponseSchema_data_lineItems_prices_currencyOptions

@dataclass
class SavePlanResponseSchema_data_lineItems_prices(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The archivedAt property
    archived_at: Optional[str] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The currencyOptions property
    currency_options: Optional[list[SavePlanResponseSchema_data_lineItems_prices_currencyOptions]] = None
    # The id property
    id: Optional[str] = None
    # The intervalCount property
    interval_count: Optional[int] = None
    # The lineItemId property
    line_item_id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The stripePriceId property
    stripe_price_id: Optional[str] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SavePlanResponseSchema_data_lineItems_prices:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SavePlanResponseSchema_data_lineItems_prices
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SavePlanResponseSchema_data_lineItems_prices()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .save_plan_response_schema_data_line_items_prices_currency_options import SavePlanResponseSchema_data_lineItems_prices_currencyOptions

        from .save_plan_response_schema_data_line_items_prices_currency_options import SavePlanResponseSchema_data_lineItems_prices_currencyOptions

        fields: dict[str, Callable[[Any], None]] = {
            "archivedAt": lambda n : setattr(self, 'archived_at', n.get_str_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "currencyOptions": lambda n : setattr(self, 'currency_options', n.get_collection_of_object_values(SavePlanResponseSchema_data_lineItems_prices_currencyOptions)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "intervalCount": lambda n : setattr(self, 'interval_count', n.get_int_value()),
            "lineItemId": lambda n : setattr(self, 'line_item_id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "stripePriceId": lambda n : setattr(self, 'stripe_price_id', n.get_str_value()),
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
        writer.write_str_value("archivedAt", self.archived_at)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_collection_of_object_values("currencyOptions", self.currency_options)
        writer.write_str_value("id", self.id)
        writer.write_int_value("intervalCount", self.interval_count)
        writer.write_str_value("lineItemId", self.line_item_id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_str_value("stripePriceId", self.stripe_price_id)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

