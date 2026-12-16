from enum import Enum

class Post_paymentMethodCollection(str, Enum):
    Always = "always"
    If_required = "if_required"

