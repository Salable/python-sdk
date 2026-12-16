from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .currency_options_tiers import CurrencyOptionsTiers
    from .line_items_prices_currency_options_currency import LineItemsPricesCurrencyOptions_currency

@dataclass
class LineItemsPricesCurrencyOptions(Parsable):
    # The currency property
    currency: Optional[LineItemsPricesCurrencyOptions_currency] = None
    # The id property
    id: Optional[str] = None
    # The tiers property
    tiers: Optional[list[CurrencyOptionsTiers]] = None
    # The unitAmount property
    unit_amount: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> LineItemsPricesCurrencyOptions:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: LineItemsPricesCurrencyOptions
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return LineItemsPricesCurrencyOptions()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .currency_options_tiers import CurrencyOptionsTiers
        from .line_items_prices_currency_options_currency import LineItemsPricesCurrencyOptions_currency

        from .currency_options_tiers import CurrencyOptionsTiers
        from .line_items_prices_currency_options_currency import LineItemsPricesCurrencyOptions_currency

        fields: dict[str, Callable[[Any], None]] = {
            "currency": lambda n : setattr(self, 'currency', n.get_enum_value(LineItemsPricesCurrencyOptions_currency)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "tiers": lambda n : setattr(self, 'tiers', n.get_collection_of_object_values(CurrencyOptionsTiers)),
            "unitAmount": lambda n : setattr(self, 'unit_amount', n.get_float_value()),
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
        writer.write_enum_value("currency", self.currency)
        writer.write_str_value("id", self.id)
        writer.write_collection_of_object_values("tiers", self.tiers)
        writer.write_float_value("unitAmount", self.unit_amount)
    

