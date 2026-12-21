from enum import Enum

class BillingScheme(str, Enum):
    Fixed = "fixed"
    Per_unit = "per_unit"
    Tiered = "tiered"
    Flat_rate = "flat_rate"

