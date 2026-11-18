from enum import Enum

class BatchSubscriptionActionsRequestSchema_action(str, Enum):
    Cancel = "cancel"
    EnableAutoRenew = "enable-auto-renew"
    DisableAutoRenew = "disable-auto-renew"
    Delete = "delete"

