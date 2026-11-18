from enum import Enum

class CreateCartRequestSchema_interval(str, Enum):
    Day = "day"
    Week = "week"
    Month = "month"
    Year = "year"

