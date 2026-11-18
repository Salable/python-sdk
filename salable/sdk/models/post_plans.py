from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .post_plans_metadata import PostPlansMetadata

@dataclass
class PostPlans(Parsable):
    # A grantee is any entity that receives access to features or entitlements through a Subscription. These can represent users, teams, projects, boards, workspaces, or any other entity in your application that needs feature access.
    grantee: Optional[str] = None
    # Per-line-item quantity overrides, keyed by line item slug. Only applicable to non-metered line items with a maxQuantity more than 1.
    metadata: Optional[PostPlansMetadata] = None
    # The ID of the plan to subscribe to.
    plan_id: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> PostPlans:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: PostPlans
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return PostPlans()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .post_plans_metadata import PostPlansMetadata

        from .post_plans_metadata import PostPlansMetadata

        fields: dict[str, Callable[[Any], None]] = {
            "grantee": lambda n : setattr(self, 'grantee', n.get_str_value()),
            "metadata": lambda n : setattr(self, 'metadata', n.get_object_value(PostPlansMetadata)),
            "planId": lambda n : setattr(self, 'plan_id', n.get_str_value()),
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
        writer.write_str_value("grantee", self.grantee)
        writer.write_object_value("metadata", self.metadata)
        writer.write_str_value("planId", self.plan_id)
    

