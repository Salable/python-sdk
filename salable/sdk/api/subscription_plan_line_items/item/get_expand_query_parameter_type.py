from enum import Enum

class GetExpandQueryParameterType(str, Enum):
    LineItem = "lineItem"
    SubscriptionPlan = "subscriptionPlan"

