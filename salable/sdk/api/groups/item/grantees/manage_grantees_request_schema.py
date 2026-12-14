from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .....models.manage_grantees_request_schema_add import ManageGranteesRequestSchemaAdd
    from .....models.manage_grantees_request_schema_remove import ManageGranteesRequestSchemaRemove
    from .....models.manage_grantees_request_schema_replace import ManageGranteesRequestSchemaReplace

@dataclass
class ManageGranteesRequestSchema(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes ManageGranteesRequestSchemaAdd, ManageGranteesRequestSchemaRemove, ManageGranteesRequestSchemaReplace
    """
    # Composed type representation for type ManageGranteesRequestSchemaAdd
    manage_grantees_request_schema_add: Optional[ManageGranteesRequestSchemaAdd] = None
    # Composed type representation for type ManageGranteesRequestSchemaRemove
    manage_grantees_request_schema_remove: Optional[ManageGranteesRequestSchemaRemove] = None
    # Composed type representation for type ManageGranteesRequestSchemaReplace
    manage_grantees_request_schema_replace: Optional[ManageGranteesRequestSchemaReplace] = None
    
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
        from .....models.manage_grantees_request_schema_add import ManageGranteesRequestSchemaAdd

        result.manage_grantees_request_schema_add = ManageGranteesRequestSchemaAdd()
        from .....models.manage_grantees_request_schema_remove import ManageGranteesRequestSchemaRemove

        result.manage_grantees_request_schema_remove = ManageGranteesRequestSchemaRemove()
        from .....models.manage_grantees_request_schema_replace import ManageGranteesRequestSchemaReplace

        result.manage_grantees_request_schema_replace = ManageGranteesRequestSchemaReplace()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .....models.manage_grantees_request_schema_add import ManageGranteesRequestSchemaAdd
        from .....models.manage_grantees_request_schema_remove import ManageGranteesRequestSchemaRemove
        from .....models.manage_grantees_request_schema_replace import ManageGranteesRequestSchemaReplace

        if self.manage_grantees_request_schema_add or self.manage_grantees_request_schema_remove or self.manage_grantees_request_schema_replace:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.manage_grantees_request_schema_add, self.manage_grantees_request_schema_remove, self.manage_grantees_request_schema_replace)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value(None, self.manage_grantees_request_schema_add, self.manage_grantees_request_schema_remove, self.manage_grantees_request_schema_replace)
    

