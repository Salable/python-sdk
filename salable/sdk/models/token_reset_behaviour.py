from enum import Enum

class TokenResetBehaviour(str, Enum):
    Reset = "reset"
    Accumulate = "accumulate"

