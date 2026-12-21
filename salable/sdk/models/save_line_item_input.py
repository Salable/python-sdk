from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .billing_scheme import BillingScheme
    from .interval_type import IntervalType
    from .save_line_item_input_prices import SaveLineItemInput_prices
    from .save_line_item_input_price_type import SaveLineItemInput_priceType
    from .tiers_mode import TiersMode
    from .token_reset_behaviour import TokenResetBehaviour

@dataclass
class SaveLineItemInput(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The allowChangingQuantity property
    allow_changing_quantity: Optional[bool] = False
    # The isActive property
    is_active: Optional[bool] = True
    # The isUnlimited property
    is_unlimited: Optional[bool] = False
    # The archivedAt property
    archived_at: Optional[datetime.datetime] = None
    # The billingScheme property
    billing_scheme: Optional[BillingScheme] = None
    # The id property
    id: Optional[str] = None
    # The intervalType property
    interval_type: Optional[IntervalType] = None
    # The maxQuantity property
    max_quantity: Optional[int] = None
    # The meterSlug property
    meter_slug: Optional[str] = None
    # The minQuantity property
    min_quantity: Optional[int] = None
    # The name property
    name: Optional[str] = None
    # The nickname property
    nickname: Optional[str] = None
    # The priceType property
    price_type: Optional[SaveLineItemInput_priceType] = None
    # The prices property
    prices: Optional[list[SaveLineItemInput_prices]] = None
    # The slug property
    slug: Optional[str] = None
    # The tiersMode property
    tiers_mode: Optional[TiersMode] = None
    # The tokenExpiryDays property
    token_expiry_days: Optional[int] = None
    # The tokenQuantity property
    token_quantity: Optional[int] = None
    # The tokenResetBehaviour property
    token_reset_behaviour: Optional[TokenResetBehaviour] = None
    # The tokenSlug property
    token_slug: Optional[str] = None
    # The unitLabel property
    unit_label: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SaveLineItemInput:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SaveLineItemInput
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SaveLineItemInput()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .billing_scheme import BillingScheme
        from .interval_type import IntervalType
        from .save_line_item_input_prices import SaveLineItemInput_prices
        from .save_line_item_input_price_type import SaveLineItemInput_priceType
        from .tiers_mode import TiersMode
        from .token_reset_behaviour import TokenResetBehaviour

        from .billing_scheme import BillingScheme
        from .interval_type import IntervalType
        from .save_line_item_input_prices import SaveLineItemInput_prices
        from .save_line_item_input_price_type import SaveLineItemInput_priceType
        from .tiers_mode import TiersMode
        from .token_reset_behaviour import TokenResetBehaviour

        fields: dict[str, Callable[[Any], None]] = {
            "allowChangingQuantity": lambda n : setattr(self, 'allow_changing_quantity', n.get_bool_value()),
            "archivedAt": lambda n : setattr(self, 'archived_at', n.get_datetime_value()),
            "billingScheme": lambda n : setattr(self, 'billing_scheme', n.get_enum_value(BillingScheme)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "intervalType": lambda n : setattr(self, 'interval_type', n.get_enum_value(IntervalType)),
            "isActive": lambda n : setattr(self, 'is_active', n.get_bool_value()),
            "isUnlimited": lambda n : setattr(self, 'is_unlimited', n.get_bool_value()),
            "maxQuantity": lambda n : setattr(self, 'max_quantity', n.get_int_value()),
            "meterSlug": lambda n : setattr(self, 'meter_slug', n.get_str_value()),
            "minQuantity": lambda n : setattr(self, 'min_quantity', n.get_int_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "nickname": lambda n : setattr(self, 'nickname', n.get_str_value()),
            "priceType": lambda n : setattr(self, 'price_type', n.get_enum_value(SaveLineItemInput_priceType)),
            "prices": lambda n : setattr(self, 'prices', n.get_collection_of_object_values(SaveLineItemInput_prices)),
            "slug": lambda n : setattr(self, 'slug', n.get_str_value()),
            "tiersMode": lambda n : setattr(self, 'tiers_mode', n.get_enum_value(TiersMode)),
            "tokenExpiryDays": lambda n : setattr(self, 'token_expiry_days', n.get_int_value()),
            "tokenQuantity": lambda n : setattr(self, 'token_quantity', n.get_int_value()),
            "tokenResetBehaviour": lambda n : setattr(self, 'token_reset_behaviour', n.get_enum_value(TokenResetBehaviour)),
            "tokenSlug": lambda n : setattr(self, 'token_slug', n.get_str_value()),
            "unitLabel": lambda n : setattr(self, 'unit_label', n.get_str_value()),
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
        writer.write_bool_value("allowChangingQuantity", self.allow_changing_quantity)
        writer.write_datetime_value("archivedAt", self.archived_at)
        writer.write_enum_value("billingScheme", self.billing_scheme)
        writer.write_str_value("id", self.id)
        writer.write_enum_value("intervalType", self.interval_type)
        writer.write_bool_value("isActive", self.is_active)
        writer.write_bool_value("isUnlimited", self.is_unlimited)
        writer.write_int_value("maxQuantity", self.max_quantity)
        writer.write_str_value("meterSlug", self.meter_slug)
        writer.write_int_value("minQuantity", self.min_quantity)
        writer.write_str_value("name", self.name)
        writer.write_str_value("nickname", self.nickname)
        writer.write_enum_value("priceType", self.price_type)
        writer.write_collection_of_object_values("prices", self.prices)
        writer.write_str_value("slug", self.slug)
        writer.write_enum_value("tiersMode", self.tiers_mode)
        writer.write_int_value("tokenExpiryDays", self.token_expiry_days)
        writer.write_int_value("tokenQuantity", self.token_quantity)
        writer.write_enum_value("tokenResetBehaviour", self.token_reset_behaviour)
        writer.write_str_value("tokenSlug", self.token_slug)
        writer.write_str_value("unitLabel", self.unit_label)
        writer.write_additional_data_value(self.additional_data)
    

