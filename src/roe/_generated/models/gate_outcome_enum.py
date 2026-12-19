from enum import Enum

class GateOutcomeEnum(str, Enum):
    CANCELLED = "cancelled"
    EXPIRED = "expired"
    NO_RESPONSE = "no_response"
    RESOLVED = "resolved"
    ROUND_LIMIT = "round_limit"

    def __str__(self) -> str:
        return str(self.value)
