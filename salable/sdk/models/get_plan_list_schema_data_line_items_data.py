from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_plan_list_schema_data_line_items_data_meter import GetPlanListSchema_data_lineItems_data_meter
    from .get_plan_list_schema_data_line_items_data_prices import GetPlanListSchema_data_lineItems_data_prices
    from .get_plan_list_schema_data_line_items_data_price_type import GetPlanListSchema_data_lineItems_data_priceType
    from .get_plan_list_schema_data_line_items_data_token import GetPlanListSchema_data_lineItems_data_token

@dataclass
class GetPlanListSchema_data_lineItems_data(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The allowChangingQuantity property
    allow_changing_quantity: Optional[bool] = None
    # The archivedAt property
    archived_at: Optional[str] = None
    # The createdAt property
    created_at: Optional[str] = None
    # Whether this line item has been purchased and has associated subscriptions/receipts.
    has_been_purchased: Optional[bool] = None
    # The id property
    id: Optional[str] = None
    # The isActive property
    is_active: Optional[bool] = None
    # The isUnlimited property
    is_unlimited: Optional[bool] = None
    # The maxQuantity property
    max_quantity: Optional[int] = None
    # The meter property
    meter: Optional[GetPlanListSchema_data_lineItems_data_meter] = None
    # The meterId property
    meter_id: Optional[str] = None
    # The minQuantity property
    min_quantity: Optional[int] = None
    # The name property
    name: Optional[str] = None
    # The nickname property
    nickname: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The planId property
    plan_id: Optional[str] = None
    # The priceType property
    price_type: Optional[GetPlanListSchema_data_lineItems_data_priceType] = None
    # The prices property
    prices: Optional[GetPlanListSchema_data_lineItems_data_prices] = None
    # The slug property
    slug: Optional[str] = None
    # The stripeProductId property
    stripe_product_id: Optional[str] = None
    # The token property
    token: Optional[GetPlanListSchema_data_lineItems_data_token] = None
    # The tokenExpiryDays property
    token_expiry_days: Optional[int] = None
    # The tokenId property
    token_id: Optional[str] = None
    # The tokenQuantity property
    token_quantity: Optional[int] = None
    # The unitLabel property
    unit_label: Optional[str] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetPlanListSchema_data_lineItems_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetPlanListSchema_data_lineItems_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetPlanListSchema_data_lineItems_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_plan_list_schema_data_line_items_data_meter import GetPlanListSchema_data_lineItems_data_meter
        from .get_plan_list_schema_data_line_items_data_prices import GetPlanListSchema_data_lineItems_data_prices
        from .get_plan_list_schema_data_line_items_data_price_type import GetPlanListSchema_data_lineItems_data_priceType
        from .get_plan_list_schema_data_line_items_data_token import GetPlanListSchema_data_lineItems_data_token

        from .get_plan_list_schema_data_line_items_data_meter import GetPlanListSchema_data_lineItems_data_meter
        from .get_plan_list_schema_data_line_items_data_prices import GetPlanListSchema_data_lineItems_data_prices
        from .get_plan_list_schema_data_line_items_data_price_type import GetPlanListSchema_data_lineItems_data_priceType
        from .get_plan_list_schema_data_line_items_data_token import GetPlanListSchema_data_lineItems_data_token

        fields: dict[str, Callable[[Any], None]] = {
            "allowChangingQuantity": lambda n : setattr(self, 'allow_changing_quantity', n.get_bool_value()),
            "archivedAt": lambda n : setattr(self, 'archived_at', n.get_str_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "hasBeenPurchased": lambda n : setattr(self, 'has_been_purchased', n.get_bool_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "isActive": lambda n : setattr(self, 'is_active', n.get_bool_value()),
            "isUnlimited": lambda n : setattr(self, 'is_unlimited', n.get_bool_value()),
            "maxQuantity": lambda n : setattr(self, 'max_quantity', n.get_int_value()),
            "meter": lambda n : setattr(self, 'meter', n.get_object_value(GetPlanListSchema_data_lineItems_data_meter)),
            "meterId": lambda n : setattr(self, 'meter_id', n.get_str_value()),
            "minQuantity": lambda n : setattr(self, 'min_quantity', n.get_int_value()),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "nickname": lambda n : setattr(self, 'nickname', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "planId": lambda n : setattr(self, 'plan_id', n.get_str_value()),
            "priceType": lambda n : setattr(self, 'price_type', n.get_object_value(GetPlanListSchema_data_lineItems_data_priceType)),
            "prices": lambda n : setattr(self, 'prices', n.get_object_value(GetPlanListSchema_data_lineItems_data_prices)),
            "slug": lambda n : setattr(self, 'slug', n.get_str_value()),
            "stripeProductId": lambda n : setattr(self, 'stripe_product_id', n.get_str_value()),
            "token": lambda n : setattr(self, 'token', n.get_object_value(GetPlanListSchema_data_lineItems_data_token)),
            "tokenExpiryDays": lambda n : setattr(self, 'token_expiry_days', n.get_int_value()),
            "tokenId": lambda n : setattr(self, 'token_id', n.get_str_value()),
            "tokenQuantity": lambda n : setattr(self, 'token_quantity', n.get_int_value()),
            "unitLabel": lambda n : setattr(self, 'unit_label', n.get_str_value()),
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
        writer.write_bool_value("allowChangingQuantity", self.allow_changing_quantity)
        writer.write_str_value("archivedAt", self.archived_at)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_bool_value("hasBeenPurchased", self.has_been_purchased)
        writer.write_str_value("id", self.id)
        writer.write_bool_value("isActive", self.is_active)
        writer.write_bool_value("isUnlimited", self.is_unlimited)
        writer.write_int_value("maxQuantity", self.max_quantity)
        writer.write_object_value("meter", self.meter)
        writer.write_str_value("meterId", self.meter_id)
        writer.write_int_value("minQuantity", self.min_quantity)
        writer.write_str_value("name", self.name)
        writer.write_str_value("nickname", self.nickname)
        writer.write_str_value("organisation", self.organisation)
        writer.write_str_value("planId", self.plan_id)
        writer.write_object_value("priceType", self.price_type)
        writer.write_object_value("prices", self.prices)
        writer.write_str_value("slug", self.slug)
        writer.write_str_value("stripeProductId", self.stripe_product_id)
        writer.write_object_value("token", self.token)
        writer.write_int_value("tokenExpiryDays", self.token_expiry_days)
        writer.write_str_value("tokenId", self.token_id)
        writer.write_int_value("tokenQuantity", self.token_quantity)
        writer.write_str_value("unitLabel", self.unit_label)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

