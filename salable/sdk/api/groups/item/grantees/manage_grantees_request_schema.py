from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import ComposedTypeWrapper, Parsable, ParseNode, ParseNodeHelper, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .....models.grantee_add import GranteeAdd
    from .....models.grantee_remove import GranteeRemove
    from .....models.grantee_replace import GranteeReplace

@dataclass
class ManageGranteesRequestSchema(ComposedTypeWrapper, Parsable):
    """
    Composed type wrapper for classes GranteeAdd, GranteeRemove, GranteeReplace
    """
    # Composed type representation for type GranteeAdd
    grantee_add: Optional[GranteeAdd] = None
    # Composed type representation for type GranteeRemove
    grantee_remove: Optional[GranteeRemove] = None
    # Composed type representation for type GranteeReplace
    grantee_replace: Optional[GranteeReplace] = None
    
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
        from .....models.grantee_add import GranteeAdd

        result.grantee_add = GranteeAdd()
        from .....models.grantee_remove import GranteeRemove

        result.grantee_remove = GranteeRemove()
        from .....models.grantee_replace import GranteeReplace

        result.grantee_replace = GranteeReplace()
        return result
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .....models.grantee_add import GranteeAdd
        from .....models.grantee_remove import GranteeRemove
        from .....models.grantee_replace import GranteeReplace

        if self.grantee_add or self.grantee_remove or self.grantee_replace:
            return ParseNodeHelper.merge_deserializers_for_intersection_wrapper(self.grantee_add, self.grantee_remove, self.grantee_replace)
        return {}
    
    def serialize(self,writer: SerializationWriter) -> None:
        """
        Serializes information the current object
        param writer: Serialization writer to use to serialize this model
        Returns: None
        """
        if writer is None:
            raise TypeError("writer cannot be null.")
        writer.write_object_value(None, self.grantee_add, self.grantee_remove, self.grantee_replace)
    

