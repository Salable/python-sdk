from enum import Enum

class CancellationTiming(str, Enum):
    Now = "now"
    End = "end"

