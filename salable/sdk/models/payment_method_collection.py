from enum import Enum

class PaymentMethodCollection(str, Enum):
    Always = "always"
    If_required = "if_required"

