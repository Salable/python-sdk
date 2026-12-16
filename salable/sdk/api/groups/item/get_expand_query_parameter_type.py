from enum import Enum

class GetExpandQueryParameterType(str, Enum):
    Owner = "owner"
    Memberships = "memberships"
    SubscriptionPlans = "subscriptionPlans"

