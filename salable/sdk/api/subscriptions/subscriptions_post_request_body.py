from __future__ import annotations
import datetime
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .subscriptions_post_request_body_interval import SubscriptionsPostRequestBody_interval
    from .subscriptions_post_request_body_plans import SubscriptionsPostRequestBody_plans

@dataclass
class SubscriptionsPostRequestBody(Parsable):
    # When `true`, the subscription will be cancelled at the end of the current billing period rather than renewing. Required and must be `true` when `expiryDate` is provided without an `interval`.
    cancel_at_period_end: Optional[bool] = None
    # A future ISO 8601 date-time with a timezone offset or `Z`. The value is stored and compared in UTC. When `interval` is omitted, `cancelAtPeriodEnd` must be `true`. Cannot be used together with `isPerpetual`.
    expiry_date: Optional[datetime.datetime] = None
    # When `true`, tier-tag conflicts between requested plans or an owner's active subscriptions are ignored.
    ignore_tier_tag_restrictions: Optional[bool] = None
    # The billing interval for the subscription. One of `day`, `week`, `month`, `year`.
    interval: Optional[SubscriptionsPostRequestBody_interval] = None
    # The number of intervals between each billing cycle. For example, `2` with interval `month` means every 2 months.
    interval_count: Optional[float] = None
    # When `true`, the subscription never expires. Cannot be used together with `expiryDate` or `cancelAtPeriodEnd`.
    is_perpetual: Optional[bool] = None
    # An owner is the tenant a subscription, cart, receipt, or usage record belongs to. Usually a team, organization, or workspace ID, or the user ID for single-user products.
    owner: Optional[str] = None
    # The plans to include in this subscription. At least one plan is required.
    plans: Optional[list[SubscriptionsPostRequestBody_plans]] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> SubscriptionsPostRequestBody:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: SubscriptionsPostRequestBody
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return SubscriptionsPostRequestBody()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .subscriptions_post_request_body_interval import SubscriptionsPostRequestBody_interval
        from .subscriptions_post_request_body_plans import SubscriptionsPostRequestBody_plans

        from .subscriptions_post_request_body_interval import SubscriptionsPostRequestBody_interval
        from .subscriptions_post_request_body_plans import SubscriptionsPostRequestBody_plans

        fields: dict[str, Callable[[Any], None]] = {
            "cancelAtPeriodEnd": lambda n : setattr(self, 'cancel_at_period_end', n.get_bool_value()),
            "expiryDate": lambda n : setattr(self, 'expiry_date', n.get_datetime_value()),
            "ignoreTierTagRestrictions": lambda n : setattr(self, 'ignore_tier_tag_restrictions', n.get_bool_value()),
            "interval": lambda n : setattr(self, 'interval', n.get_enum_value(SubscriptionsPostRequestBody_interval)),
            "intervalCount": lambda n : setattr(self, 'interval_count', n.get_float_value()),
            "isPerpetual": lambda n : setattr(self, 'is_perpetual', n.get_bool_value()),
            "owner": lambda n : setattr(self, 'owner', n.get_str_value()),
            "plans": lambda n : setattr(self, 'plans', n.get_collection_of_object_values(SubscriptionsPostRequestBody_plans)),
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
        writer.write_bool_value("cancelAtPeriodEnd", self.cancel_at_period_end)
        writer.write_datetime_value("expiryDate", self.expiry_date)
        writer.write_bool_value("ignoreTierTagRestrictions", self.ignore_tier_tag_restrictions)
        writer.write_enum_value("interval", self.interval)
        writer.write_float_value("intervalCount", self.interval_count)
        writer.write_bool_value("isPerpetual", self.is_perpetual)
        writer.write_str_value("owner", self.owner)
        writer.write_collection_of_object_values("plans", self.plans)
    

