from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .....models.manage_grantees_request_schema_member1 import ManageGranteesRequestSchemaMember1
    from .....models.manage_grantees_request_schema_member2 import ManageGranteesRequestSchemaMember2
    from .....models.manage_grantees_request_schema_member3 import ManageGranteesRequestSchemaMember3

@dataclass
class ManageGranteesRequestSchema(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes ManageGranteesRequestSchemaMember1, ManageGranteesRequestSchemaMember2, ManageGranteesRequestSchemaMember3
    """
    # Composed type representation for type ManageGranteesRequestSchemaMember1
    manage_grantees_request_schema_member1: Optional[ManageGranteesRequestSchemaMember1] = None
    # Composed type representation for type ManageGranteesRequestSchemaMember2
    manage_grantees_request_schema_member2: Optional[ManageGranteesRequestSchemaMember2] = None
    # Composed type representation for type ManageGranteesRequestSchemaMember3
    manage_grantees_request_schema_member3: Optional[ManageGranteesRequestSchemaMember3] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> ManageGranteesRequestSchema:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: ManageGranteesRequestSchema
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        result = ManageGranteesRequestSchema()
        from .....models.manage_grantees_request_schema_member1 import ManageGranteesRequestSchemaMember1

        result.manage_grantees_request_schema_member1 = ManageGranteesRequestSchemaMember1()
        from .....models.manage_grantees_request_schema_member2 import ManageGranteesRequestSchemaMember2

        result.manage_grantees_request_schema_member2 = ManageGranteesRequestSchemaMember2()
        from .....models.manage_grantees_request_schema_member3 import ManageGranteesRequestSchemaMember3

        result.manage_grantees_request_schema_member3 = ManageGranteesRequestSchemaMember3()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .....models.manage_grantees_request_schema_member1 import ManageGranteesRequestSchemaMember1
        from .....models.manage_grantees_request_schema_member2 import ManageGranteesRequestSchemaMember2
        from .....models.manage_grantees_request_schema_member3 import ManageGranteesRequestSchemaMember3

        if self.manage_grantees_request_schema_member1 or self.manage_grantees_request_schema_member2 or self.manage_grantees_request_schema_member3:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.manage_grantees_request_schema_member1, self.manage_grantees_request_schema_member2, self.manage_grantees_request_schema_member3)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value(None, self.manage_grantees_request_schema_member1, self.manage_grantees_request_schema_member2, self.manage_grantees_request_schema_member3)
    

