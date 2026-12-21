from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .billing_interval import BillingInterval
    from .currency import Currency
    from .save_currency_option_input import SaveCurrencyOptionInput

@dataclass
class SaveLineItemInput_prices(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The archivedAt property
    archived_at: Optional[datetime.datetime] = None
    # The currencyOptions property
    currency_options: Optional[list[SaveCurrencyOptionInput]] = None
    # The defaultCurrency property
    default_currency: Optional[Currency] = None
    # The id property
    id: Optional[str] = None
    # The interval property
    interval: Optional[BillingInterval] = None
    # The intervalCount property
    interval_count: Optional[float] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SaveLineItemInput_prices:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SaveLineItemInput_prices
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SaveLineItemInput_prices()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .billing_interval import BillingInterval
        from .currency import Currency
        from .save_currency_option_input import SaveCurrencyOptionInput

        from .billing_interval import BillingInterval
        from .currency import Currency
        from .save_currency_option_input import SaveCurrencyOptionInput

        fields: dict[str, Callable[[Any], None]] = {
            "archivedAt": lambda n : setattr(self, 'archived_at', n.get_datetime_value()),
            "currencyOptions": lambda n : setattr(self, 'currency_options', n.get_collection_of_object_values(SaveCurrencyOptionInput)),
            "defaultCurrency": lambda n : setattr(self, 'default_currency', n.get_enum_value(Currency)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "interval": lambda n : setattr(self, 'interval', n.get_enum_value(BillingInterval)),
            "intervalCount": lambda n : setattr(self, 'interval_count', n.get_float_value()),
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
        writer.write_datetime_value("archivedAt", self.archived_at)
        writer.write_collection_of_object_values("currencyOptions", self.currency_options)
        writer.write_enum_value("defaultCurrency", self.default_currency)
        writer.write_str_value("id", self.id)
        writer.write_enum_value("interval", self.interval)
        writer.write_float_value("intervalCount", self.interval_count)
        writer.write_additional_data_value(self.additional_data)
    

