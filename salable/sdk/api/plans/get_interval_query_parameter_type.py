from enum import Enum

class GetIntervalQueryParameterType(str, Enum):
    Day = "day"
    Week = "week"
    Month = "month"
    Year = "year"
    One_off = "one_off"

