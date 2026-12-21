from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .plan_subscription_owner_email_address import PlanSubscriptionOwner_emailAddress
    from .plan_subscription_owner_name import PlanSubscriptionOwner_name
    from .plan_subscription_owner_stripe_customer_id import PlanSubscriptionOwner_stripeCustomerId

@dataclass
class PlanSubscriptionOwner(Parsable):
    # The createdAt property
    created_at: Optional[str] = None
    # The emailAddress property
    email_address: Optional[PlanSubscriptionOwner_emailAddress] = None
    # The id property
    id: Optional[str] = None
    # The name property
    name: Optional[PlanSubscriptionOwner_name] = None
    # The organisation property
    organisation: Optional[str] = None
    # The stripeCustomerId property
    stripe_customer_id: Optional[PlanSubscriptionOwner_stripeCustomerId] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    # The value property
    value: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PlanSubscriptionOwner:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PlanSubscriptionOwner
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PlanSubscriptionOwner()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .plan_subscription_owner_email_address import PlanSubscriptionOwner_emailAddress
        from .plan_subscription_owner_name import PlanSubscriptionOwner_name
        from .plan_subscription_owner_stripe_customer_id import PlanSubscriptionOwner_stripeCustomerId

        from .plan_subscription_owner_email_address import PlanSubscriptionOwner_emailAddress
        from .plan_subscription_owner_name import PlanSubscriptionOwner_name
        from .plan_subscription_owner_stripe_customer_id import PlanSubscriptionOwner_stripeCustomerId

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "emailAddress": lambda n : setattr(self, 'email_address', n.get_object_value(PlanSubscriptionOwner_emailAddress)),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "name": lambda n : setattr(self, 'name', n.get_object_value(PlanSubscriptionOwner_name)),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "stripeCustomerId": lambda n : setattr(self, 'stripe_customer_id', n.get_object_value(PlanSubscriptionOwner_stripeCustomerId)),
            "updatedAt": lambda n : setattr(self, 'updated_at', n.get_str_value()),
            "value": lambda n : setattr(self, 'value', n.get_str_value()),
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
        writer.write_object_value("emailAddress", self.email_address)
        writer.write_str_value("id", self.id)
        writer.write_object_value("name", self.name)
        writer.write_str_value("organisation", self.organisation)
        writer.write_object_value("stripeCustomerId", self.stripe_customer_id)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_str_value("value", self.value)
    

