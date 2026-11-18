from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .save_plan_response_schema_data_line_items_prices_currency_options_tiers import SavePlanResponseSchema_data_lineItems_prices_currencyOptions_tiers

@dataclass
class SavePlanResponseSchema_data_lineItems_prices_currencyOptions(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The createdAt property
    created_at: Optional[str] = None
    # The currency property
    currency: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The isDefault property
    is_default: Optional[bool] = None
    # The organisation property
    organisation: Optional[str] = None
    # The priceId property
    price_id: Optional[str] = None
    # The tiers property
    tiers: Optional[list[SavePlanResponseSchema_data_lineItems_prices_currencyOptions_tiers]] = None
    # The unitAmount property
    unit_amount: Optional[float] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SavePlanResponseSchema_data_lineItems_prices_currencyOptions:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SavePlanResponseSchema_data_lineItems_prices_currencyOptions
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SavePlanResponseSchema_data_lineItems_prices_currencyOptions()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .save_plan_response_schema_data_line_items_prices_currency_options_tiers import SavePlanResponseSchema_data_lineItems_prices_currencyOptions_tiers

        from .save_plan_response_schema_data_line_items_prices_currency_options_tiers import SavePlanResponseSchema_data_lineItems_prices_currencyOptions_tiers

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isDefault": lambda n : setattr(self, 'is_default', n.get_bool_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "priceId": lambda n : setattr(self, 'price_id', n.get_str_value()),
            "tiers": lambda n : setattr(self, 'tiers', n.get_collection_of_object_values(SavePlanResponseSchema_data_lineItems_prices_currencyOptions_tiers)),
            "unitAmount": lambda n : setattr(self, 'unit_amount', n.get_float_value()),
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
        writer.write_str_value("currency", self.currency)
        writer.write_str_value("id", self.id)
        writer.write_bool_value("isDefault", self.is_default)
        writer.write_str_value("organisation", self.organisation)
        writer.write_str_value("priceId", self.price_id)
        writer.write_collection_of_object_values("tiers", self.tiers)
        writer.write_float_value("unitAmount", self.unit_amount)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

