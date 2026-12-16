from enum import Enum

class GetExpandQueryParameterType(str, Enum):
    Plan = "plan"
    Subscription = "subscription"
    SubscriptionPlanLineItems = "subscriptionPlanLineItems"
    Owner = "owner"
    Group = "group"

