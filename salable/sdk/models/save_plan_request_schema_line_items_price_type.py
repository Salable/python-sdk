from enum import Enum

class SavePlanRequestSchema_lineItems_priceType(str, Enum):
    Flat_rate = "flat_rate"
    Per_seat = "per_seat"
    Metered = "metered"
    Token = "token"

