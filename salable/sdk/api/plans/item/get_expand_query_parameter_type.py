from enum import Enum

class GetExpandQueryParameterType(str, Enum):
    Entitlements = "entitlements"
    LineItems = "lineItems"
    Product = "product"
    SubscriptionPlans = "subscriptionPlans"
    TierTag = "tierTag"

