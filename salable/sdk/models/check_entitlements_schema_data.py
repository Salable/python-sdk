from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .check_entitlements_schema_data_entitlements import CheckEntitlementsSchema_data_entitlements

@dataclass
class CheckEntitlementsSchema_data(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The entitlements property
    entitlements: Optional[list[CheckEntitlementsSchema_data_entitlements]] = None
    # The signature property
    signature: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CheckEntitlementsSchema_data:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CheckEntitlementsSchema_data
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CheckEntitlementsSchema_data()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .check_entitlements_schema_data_entitlements import CheckEntitlementsSchema_data_entitlements

        from .check_entitlements_schema_data_entitlements import CheckEntitlementsSchema_data_entitlements

        fields: dict[str, Callable[[Any], None]] = {
            "entitlements": lambda n : setattr(self, 'entitlements', n.get_collection_of_object_values(CheckEntitlementsSchema_data_entitlements)),
            "signature": lambda n : setattr(self, 'signature', n.get_str_value()),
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
        writer.write_collection_of_object_values("entitlements", self.entitlements)
        writer.write_str_value("signature", self.signature)
        writer.write_additional_data_value(self.additional_data)
    

