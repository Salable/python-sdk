from enum import Enum

class UpdateLineItemRequestSchemaFlatRate_billingScheme(str, Enum):
    Fixed = "fixed"
    Per_unit = "per_unit"
    Tiered = "tiered"
    Flat_rate = "flat_rate"

