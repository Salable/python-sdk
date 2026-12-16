from enum import Enum

class GetStatusQueryParameterType(str, Enum):
    Active = "active"
    Inactive = "inactive"

