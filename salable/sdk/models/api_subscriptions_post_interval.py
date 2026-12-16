from enum import Enum

class ApiSubscriptionsPost_interval(str, Enum):
    Day = "day"
    Week = "week"
    Month = "month"
    Year = "year"

