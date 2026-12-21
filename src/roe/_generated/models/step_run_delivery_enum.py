from enum import StrEnum

class StepRunDeliveryEnum(StrEnum):
    SENDING = "sending"
    SENT = "sent"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
