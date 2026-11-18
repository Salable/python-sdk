from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .update_line_item_request_schema_member4_billing_scheme import UpdateLineItemRequestSchemaMember4_billingScheme
    from .update_line_item_request_schema_member4_interval_type import UpdateLineItemRequestSchemaMember4_intervalType
    from .update_line_item_request_schema_member4_tiers_mode import UpdateLineItemRequestSchemaMember4_tiersMode
    from .update_line_item_request_schema_member4_token_reset_behaviour import UpdateLineItemRequestSchemaMember4_tokenResetBehaviour

@dataclass
class UpdateLineItemRequestSchemaMember4(Parsable):
    # The allowChangingQuantity property
    allow_changing_quantity: Optional[bool] = False
    # The isActive property
    is_active: Optional[bool] = True
    # The isUnlimited property
    is_unlimited: Optional[bool] = False
    # The billingScheme property
    billing_scheme: Optional[UpdateLineItemRequestSchemaMember4_billingScheme] = None
    # The intervalType property
    interval_type: Optional[UpdateLineItemRequestSchemaMember4_intervalType] = None
    # The maxQuantity property
    max_quantity: Optional[int] = None
    # The minQuantity property
    min_quantity: Optional[float] = None
    # The name property
    name: Optional[str] = None
    # The nickname property
    nickname: Optional[str] = None
    # The priceType property
    price_type: Optional[str] = None
    # The slug property
    slug: Optional[str] = None
    # The tiersMode property
    tiers_mode: Optional[UpdateLineItemRequestSchemaMember4_tiersMode] = None
    # The tokenExpiryDays property
    token_expiry_days: Optional[int] = None
    # The tokenQuantity property
    token_quantity: Optional[int] = None
    # The tokenResetBehaviour property
    token_reset_behaviour: Optional[UpdateLineItemRequestSchemaMember4_tokenResetBehaviour] = None
    # The tokenSlug property
    token_slug: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> UpdateLineItemRequestSchemaMember4:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: UpdateLineItemRequestSchemaMember4
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return UpdateLineItemRequestSchemaMember4()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .update_line_item_request_schema_member4_billing_scheme import UpdateLineItemRequestSchemaMember4_billingScheme
        from .update_line_item_request_schema_member4_interval_type import UpdateLineItemRequestSchemaMember4_intervalType
        from .update_line_item_request_schema_member4_tiers_mode import UpdateLineItemRequestSchemaMember4_tiersMode
        from .update_line_item_request_schema_member4_token_reset_behaviour import UpdateLineItemRequestSchemaMember4_tokenResetBehaviour

        from .update_line_item_request_schema_member4_billing_scheme import UpdateLineItemRequestSchemaMember4_billingScheme
        from .update_line_item_request_schema_member4_interval_type import UpdateLineItemRequestSchemaMember4_intervalType
        from .update_line_item_request_schema_member4_tiers_mode import UpdateLineItemRequestSchemaMember4_tiersMode
        from .update_line_item_request_schema_member4_token_reset_behaviour import UpdateLineItemRequestSchemaMember4_tokenResetBehaviour

        fields: dict[str, Callable[[Any], None]] = {
            "allowChangingQuantity": lambda n : setattr(self, 'allow_changing_quantity', n.get_bool_value()),
            "billingScheme": lambda n : setattr(self, 'billing_scheme', n.get_enum_value(UpdateLineItemRequestSchemaMember4_billingScheme)),
            "intervalType": lambda n : setattr(self, 'interval_type', n.get_enum_value(UpdateLineItemRequestSchemaMember4_intervalType)),
            "isActive": lambda n : setattr(self, 'is_active', n.get_bool_value()),
            "isUnlimited": lambda n : setattr(self, 'is_unlimited', n.get_bool_value()),
            "maxQuantity": lambda n : setattr(self, 'max_quantity', n.get_int_value()),
            "minQuantity": lambda n : setattr(self, 'min_quantity', n.get_float_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "nickname": lambda n : setattr(self, 'nickname', n.get_str_value()),
            "priceType": lambda n : setattr(self, 'price_type', n.get_str_value()),
            "slug": lambda n : setattr(self, 'slug', n.get_str_value()),
            "tiersMode": lambda n : setattr(self, 'tiers_mode', n.get_object_value(UpdateLineItemRequestSchemaMember4_tiersMode)),
            "tokenExpiryDays": lambda n : setattr(self, 'token_expiry_days', n.get_int_value()),
            "tokenQuantity": lambda n : setattr(self, 'token_quantity', n.get_int_value()),
            "tokenResetBehaviour": lambda n : setattr(self, 'token_reset_behaviour', n.get_object_value(UpdateLineItemRequestSchemaMember4_tokenResetBehaviour)),
            "tokenSlug": lambda n : setattr(self, 'token_slug', n.get_str_value()),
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
        writer.write_float_value("minQuantity", self.min_quantity)
        writer.write_str_value("name", self.name)
        writer.write_str_value("nickname", self.nickname)
        writer.write_str_value("priceType", self.price_type)
        writer.write_str_value("slug", self.slug)
        writer.write_object_value("tiersMode", self.tiers_mode)
        writer.write_int_value("tokenExpiryDays", self.token_expiry_days)
        writer.write_int_value("tokenQuantity", self.token_quantity)
        writer.write_object_value("tokenResetBehaviour", self.token_reset_behaviour)
        writer.write_str_value("tokenSlug", self.token_slug)
    

