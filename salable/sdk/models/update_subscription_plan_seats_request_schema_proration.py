from enum import Enum

class UpdateSubscriptionPlanSeatsRequestSchema_proration(str, Enum):
    Always_invoice = "always_invoice"
    Create_prorations = "create_prorations"
    None_ = "none"

