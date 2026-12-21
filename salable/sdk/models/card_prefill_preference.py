from enum import Enum

class CardPrefillPreference(str, Enum):
    None_ = "none"
    Always = "always"
    Choice = "choice"

