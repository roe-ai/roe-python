from enum import StrEnum

class HealthEnum(StrEnum):
    CONNECTED = "connected"
    CONNECTING = "connecting"
    EXPIRED = "expired"
    FAILED = "failed"
    NEEDS_ATTENTION = "needs_attention"
    SIGN_IN_REQUIRED = "sign_in_required"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
