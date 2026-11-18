from enum import Enum

class GetTypesQueryParameterType(str, Enum):
    Subscription_created = "subscription_created"
    Subscription_updated = "subscription_updated"
    Subscription_cancelled = "subscription_cancelled"
    Usage_finalised = "usage_finalised"
    Usage_recorded = "usage_recorded"
    Receipt_created = "receipt_created"
    Owner_updated = "owner_updated"
    Tokens_accrued = "tokens_accrued"
    Tokens_consumed = "tokens_consumed"
    Tokens_overage = "tokens_overage"
    Tokens_expired = "tokens_expired"
    Ping = "ping"

