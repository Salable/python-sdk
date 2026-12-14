from __future__ import annotations
from collections.abc import Callable
from dataclasses import dataclass, field
from kiota_abstractions.serialization import Parsable, ParseNode, SerializationWriter
from typing import Any, Optional, TYPE_CHECKING, Union

if TYPE_CHECKING:
    from .get_payment_integration_list_schema_data_account_type import GetPaymentIntegrationListSchemaData_accountType
    from .get_payment_integration_list_schema_data_status import GetPaymentIntegrationListSchemaData_status

@dataclass
class GetPaymentIntegrationListSchemaData(Parsable):
    # The accountId property
    account_id: Optional[str] = None
    # The accountType property
    account_type: Optional[GetPaymentIntegrationListSchemaData_accountType] = None
    # The country property
    country: Optional[str] = None
    # The createdAt property
    created_at: Optional[str] = None
    # The id property
    id: Optional[str] = None
    # The organisation property
    organisation: Optional[str] = None
    # The status property
    status: Optional[GetPaymentIntegrationListSchemaData_status] = None
    # The updatedAt property
    updated_at: Optional[str] = None
    
    @staticmethod
    def create_from_discriminator_value(parse_node: ParseNode) -> GetPaymentIntegrationListSchemaData:
        """
        Creates a new instance of the appropriate class based on discriminator value
        param parse_node: The parse node to use to read the discriminator value and create the object
        Returns: GetPaymentIntegrationListSchemaData
        """
        if parse_node is None:
            raise TypeError("parse_node cannot be null.")
        return GetPaymentIntegrationListSchemaData()
    
    def get_field_deserializers(self,) -> dict[str, Callable[[ParseNode], None]]:
        """
        The deserialization information for the current model
        Returns: dict[str, Callable[[ParseNode], None]]
        """
        from .get_payment_integration_list_schema_data_account_type import GetPaymentIntegrationListSchemaData_accountType
        from .get_payment_integration_list_schema_data_status import GetPaymentIntegrationListSchemaData_status

        from .get_payment_integration_list_schema_data_account_type import GetPaymentIntegrationListSchemaData_accountType
        from .get_payment_integration_list_schema_data_status import GetPaymentIntegrationListSchemaData_status

        fields: dict[str, Callable[[Any], None]] = {
            "accountId": lambda n : setattr(self, 'account_id', n.get_str_value()),
            "accountType": lambda n : setattr(self, 'account_type', n.get_object_value(GetPaymentIntegrationListSchemaData_accountType)),
            "country": lambda n : setattr(self, 'country', n.get_str_value()),
            "createdAt": lambda n : setattr(self, 'created_at', n.get_str_value()),
            "id": lambda n : setattr(self, 'id', n.get_str_value()),
            "organisation": lambda n : setattr(self, 'organisation', n.get_str_value()),
            "status": lambda n : setattr(self, 'status', n.get_object_value(GetPaymentIntegrationListSchemaData_status)),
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
        writer.write_str_value("accountId", self.account_id)
        writer.write_object_value("accountType", self.account_type)
        writer.write_str_value("country", self.country)
        writer.write_str_value("createdAt", self.created_at)
        writer.write_str_value("id", self.id)
        writer.write_str_value("organisation", self.organisation)
        writer.write_object_value("status", self.status)
        writer.write_str_value("updatedAt", self.updated_at)
    

