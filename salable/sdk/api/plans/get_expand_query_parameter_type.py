from enum import Enum

class GetExpandQueryParameterType(str, Enum):
    Entitlements = "entitlements"
    LineItems = "lineItems"
    Product = "product"
    TierTag = "tierTag"

