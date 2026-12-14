from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_line_item_request_schema_metered_billing_scheme import UpdateLineItemRequestSchemaMetered_billingScheme
    from .update_line_item_request_schema_metered_interval_type import UpdateLineItemRequestSchemaMetered_intervalType
    from .update_line_item_request_schema_metered_tiers_mode import UpdateLineItemRequestSchemaMetered_tiersMode

@dataclass
class UpdateLineItemRequestSchemaMetered(Parsable):
    # The allowChangingQuantity property
    allow_changing_quantity: Optional[bool] = False
    # The isActive property
    is_active: Optional[bool] = True
    # The isUnlimited property
    is_unlimited: Optional[bool] = False
    # The billingScheme property
    billing_scheme: Optional[UpdateLineItemRequestSchemaMetered_billingScheme] = None
    # The intervalType property
    interval_type: Optional[UpdateLineItemRequestSchemaMetered_intervalType] = None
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
    price_type: Optional[str] = None
    # The slug property
    slug: Optional[str] = None
    # The tiersMode property
    tiers_mode: Optional[UpdateLineItemRequestSchemaMetered_tiersMode] = None
    # The unitLabel property
    unit_label: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateLineItemRequestSchemaMetered:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateLineItemRequestSchemaMetered
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateLineItemRequestSchemaMetered()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_line_item_request_schema_metered_billing_scheme import UpdateLineItemRequestSchemaMetered_billingScheme
        from .update_line_item_request_schema_metered_interval_type import UpdateLineItemRequestSchemaMetered_intervalType
        from .update_line_item_request_schema_metered_tiers_mode import UpdateLineItemRequestSchemaMetered_tiersMode

        from .update_line_item_request_schema_metered_billing_scheme import UpdateLineItemRequestSchemaMetered_billingScheme
        from .update_line_item_request_schema_metered_interval_type import UpdateLineItemRequestSchemaMetered_intervalType
        from .update_line_item_request_schema_metered_tiers_mode import UpdateLineItemRequestSchemaMetered_tiersMode

        fields: dict[str, Callable[[Any], None]] = {
            "allowChangingQuantity": lambda n : setattr(self, 'allow_changing_quantity', n.get_bool_value()),
            "billingScheme": lambda n : setattr(self, 'billing_scheme', n.get_enum_value(UpdateLineItemRequestSchemaMetered_billingScheme)),
            "intervalType": lambda n : setattr(self, 'interval_type', n.get_enum_value(UpdateLineItemRequestSchemaMetered_intervalType)),
            "isActive": lambda n : setattr(self, 'is_active', n.get_bool_value()),
            "isUnlimited": lambda n : setattr(self, 'is_unlimited', n.get_bool_value()),
            "maxQuantity": lambda n : setattr(self, 'max_quantity', n.get_int_value()),
            "meterSlug": lambda n : setattr(self, 'meter_slug', n.get_str_value()),
            "minQuantity": lambda n : setattr(self, 'min_quantity', n.get_int_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "nickname": lambda n : setattr(self, 'nickname', n.get_str_value()),
            "priceType": lambda n : setattr(self, 'price_type', n.get_str_value()),
            "slug": lambda n : setattr(self, 'slug', n.get_str_value()),
            "tiersMode": lambda n : setattr(self, 'tiers_mode', n.get_object_value(UpdateLineItemRequestSchemaMetered_tiersMode)),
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
        writer.write_enum_value("billingScheme", self.billing_scheme)
        writer.write_enum_value("intervalType", self.interval_type)
        writer.write_bool_value("isActive", self.is_active)
        writer.write_bool_value("isUnlimited", self.is_unlimited)
        writer.write_int_value("maxQuantity", self.max_quantity)
        writer.write_str_value("meterSlug", self.meter_slug)
        writer.write_int_value("minQuantity", self.min_quantity)
        writer.write_str_value("name", self.name)
        writer.write_str_value("nickname", self.nickname)
        writer.write_str_value("priceType", self.price_type)
        writer.write_str_value("slug", self.slug)
        writer.write_object_value("tiersMode", self.tiers_mode)
        writer.write_str_value("unitLabel", self.unit_label)
    

