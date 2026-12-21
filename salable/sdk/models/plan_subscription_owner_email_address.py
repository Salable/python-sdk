from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .plan_subscription_owner_email_address_member1 import PlanSubscriptionOwner_emailAddressMember1

@dataclass
class PlanSubscriptionOwner_emailAddress(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes PlanSubscriptionOwner_emailAddressMember1, str
    """
    # Composed type representation for type PlanSubscriptionOwner_emailAddressMember1
    plan_subscription_owner_email_address_member1: Optional[PlanSubscriptionOwner_emailAddressMember1] = None
    # Composed type representation for type str
    string: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PlanSubscriptionOwner_emailAddress:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PlanSubscriptionOwner_emailAddress
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = PlanSubscriptionOwner_emailAddress()
        if string_value := parse_node.get_str_value():
            result.string = string_value
        else:
            from .plan_subscription_owner_email_address_member1 import PlanSubscriptionOwner_emailAddressMember1

            result.plan_subscription_owner_email_address_member1 = PlanSubscriptionOwner_emailAddressMember1()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .plan_subscription_owner_email_address_member1 import PlanSubscriptionOwner_emailAddressMember1

        if self.plan_subscription_owner_email_address_member1:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.plan_subscription_owner_email_address_member1)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        if self.string:
            writer.write_str_value(None, self.string)
        else:
            writer.write_object_value(None, self.plan_subscription_owner_email_address_member1)
    

