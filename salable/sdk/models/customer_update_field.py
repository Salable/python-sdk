from enum import Enum

class CustomerUpdateField(str, Enum):
    Name = "name"
    Email = "email"
    Address = "address"
    Phone = "phone"
    Shipping = "shipping"

