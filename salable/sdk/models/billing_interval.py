from enum import Enum

class BillingInterval(str, Enum):
    Day = "day"
    Week = "week"
    Month = "month"
    Year = "year"

