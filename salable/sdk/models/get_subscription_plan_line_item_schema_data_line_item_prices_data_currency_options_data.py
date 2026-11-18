from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_subscription_plan_line_item_schema_data_line_item_prices_data_currency_options_data_tiers import GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data_tiers

@dataclass
class GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data(AdditionalDataHolder, Parsable):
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
    tiers: Optional[GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data_tiers] = None
    # The unitAmount property
    unit_amount: Optional[float] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_subscription_plan_line_item_schema_data_line_item_prices_data_currency_options_data_tiers import GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data_tiers

        from .get_subscription_plan_line_item_schema_data_line_item_prices_data_currency_options_data_tiers import GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data_tiers

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "currency": lambda n : setattr(self, 'currency', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isDefault": lambda n : setattr(self, 'is_default', n.get_bool_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "priceId": lambda n : setattr(self, 'price_id', n.get_str_value()),
            "tiers": lambda n : setattr(self, 'tiers', n.get_object_value(GetSubscriptionPlanLineItemSchema_data_lineItem_prices_data_currencyOptions_data_tiers)),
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
        writer.write_object_value("tiers", self.tiers)
        writer.write_float_value("unitAmount", self.unit_amount)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

