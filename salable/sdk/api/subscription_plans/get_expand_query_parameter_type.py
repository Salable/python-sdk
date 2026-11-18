from enum import Enum

class GetExpandQueryParameterType(str, Enum):
    SubscriptionPlanLineItems = "subscriptionPlanLineItems"
    Plan = "plan"

