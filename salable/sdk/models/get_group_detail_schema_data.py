from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_group_detail_schema_data_memberships_list import GetGroupDetailSchemaDataMembershipsList
    from .get_group_detail_schema_data_owner import GetGroupDetailSchemaDataOwner
    from .get_group_detail_schema_data_subscription_plans_list import GetGroupDetailSchemaDataSubscriptionPlansList

@dataclass
class GetGroupDetailSchemaData(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The memberships property
    memberships: Optional[GetGroupDetailSchemaDataMembershipsList] = None
    # The name property
    name: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The owner property
    owner: Optional[GetGroupDetailSchemaDataOwner] = None
    # The ownerId property
    owner_id: Optional[str] = None
    # The subscriptionPlans property
    subscription_plans: Optional[GetGroupDetailSchemaDataSubscriptionPlansList] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetGroupDetailSchemaData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetGroupDetailSchemaData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetGroupDetailSchemaData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_group_detail_schema_data_memberships_list import GetGroupDetailSchemaDataMembershipsList
        from .get_group_detail_schema_data_owner import GetGroupDetailSchemaDataOwner
        from .get_group_detail_schema_data_subscription_plans_list import GetGroupDetailSchemaDataSubscriptionPlansList

        from .get_group_detail_schema_data_memberships_list import GetGroupDetailSchemaDataMembershipsList
        from .get_group_detail_schema_data_owner import GetGroupDetailSchemaDataOwner
        from .get_group_detail_schema_data_subscription_plans_list import GetGroupDetailSchemaDataSubscriptionPlansList

        fields: dict[str, Callable[[Any], None]] = {
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "memberships": lambda n : setattr(self, 'memberships', n.get_object_value(GetGroupDetailSchemaDataMembershipsList)),
            "name": lambda n : setattr(self, 'name', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "owner": lambda n : setattr(self, 'owner', n.get_object_value(GetGroupDetailSchemaDataOwner)),
            "ownerId": lambda n : setattr(self, 'owner_id', n.get_str_value()),
            "subscriptionPlans": lambda n : setattr(self, 'subscription_plans', n.get_object_value(GetGroupDetailSchemaDataSubscriptionPlansList)),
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
        writer.write_str_value("id", self.id)
        writer.write_object_value("memberships", self.memberships)
        writer.write_str_value("name", self.name)
        writer.write_str_value("organisation", self.organisation)
        writer.write_object_value("owner", self.owner)
        writer.write_str_value("ownerId", self.owner_id)
        writer.write_object_value("subscriptionPlans", self.subscription_plans)
        writer.write_str_value("updatedAt", self.updated_at)
        writer.write_additional_data_value(self.additional_data)
    

