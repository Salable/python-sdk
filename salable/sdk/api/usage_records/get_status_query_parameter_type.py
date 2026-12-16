from enum import Enum

class GetStatusQueryParameterType(str, Enum):
    Recorded = "recorded"
    Current = "current"
    Final = "final"
    Overage = "overage"

