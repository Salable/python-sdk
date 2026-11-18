from enum import Enum

class CheckoutPostRequestBody_paymentMethodCollection(str, Enum):
    Always = "always"
    If_required = "if_required"

