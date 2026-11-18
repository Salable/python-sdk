from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import AdditionalDataHolder, Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .check_entitlements_schema_data_entitlements_type import CheckEntitlementsSchema_data_entitlements_type

@dataclass
class CheckEntitlementsSchema_data_entitlements(AdditionalDataHolder, Parsable):
    # Stores additional data not described in the OpenAPI description found when deserializing. Can be used for serialization as well.
    additional_data: dict[str, Any] = field(default_factory=dict)

    # The expiryDate property
    expiry_date: Optional[str] = None
    # The type property
    type: Optional[CheckEntitlementsSchema_data_entitlements_type] = None
    # The value property
    value: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> CheckEntitlementsSchema_data_entitlements:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: CheckEntitlementsSchema_data_entitlements
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return CheckEntitlementsSchema_data_entitlements()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .check_entitlements_schema_data_entitlements_type import CheckEntitlementsSchema_data_entitlements_type

        from .check_entitlements_schema_data_entitlements_type import CheckEntitlementsSchema_data_entitlements_type

        fields: dict[str, Callable[[Any], None]] = {
            "expiryDate": lambda n : setattr(self, 'expiry_date', n.get_str_value()),
            "type": lambda n : setattr(self, 'type', n.get_object_value(CheckEntitlementsSchema_data_entitlements_type)),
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
        writer.write_str_value("expiryDate", self.expiry_date)
        writer.write_object_value("type", self.type)
        writer.write_str_value("value", self.value)
        writer.write_additional_data_value(self.additional_data)
    

