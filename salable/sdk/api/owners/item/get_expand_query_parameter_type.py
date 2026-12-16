from enum import Enum

class GetExpandQueryParameterType(str, Enum):
    Carts = "carts"
    Subscriptions = "subscriptions"
    Groups = "groups"
    Receipts = "receipts"

