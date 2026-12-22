from enum import StrEnum

class GateKind(StrEnum):
    CUSTOMER_REPLY = "customer_reply"
    FEEDBACK = "feedback"
    MANUAL = "manual"

    def __str__(self) -> str:
        return str(self.value)
