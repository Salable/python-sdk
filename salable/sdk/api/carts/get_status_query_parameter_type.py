from enum import Enum

class GetStatusQueryParameterType(str, Enum):
    Active = "active"
    Abandoned = "abandoned"
    Complete = "complete"

