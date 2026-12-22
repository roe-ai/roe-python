from enum import StrEnum

class GateOutcomeEnum(StrEnum):
    CANCELLED = "cancelled"
    EXPIRED = "expired"
    NO_RESPONSE = "no_response"
    RESOLVED = "resolved"
    ROUND_LIMIT = "round_limit"

    def __str__(self) -> str:
        return str(self.value)
