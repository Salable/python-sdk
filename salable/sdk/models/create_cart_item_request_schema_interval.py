from enum import Enum

class CreateCartItemRequestSchema_interval(str, Enum):
    Day = "day"
    Week = "week"
    Month = "month"
    Year = "year"

