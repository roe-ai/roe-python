from enum import Enum

class GateKind(str, Enum):
    CUSTOMER_REPLY = "customer_reply"
    FEEDBACK = "feedback"
    MANUAL = "manual"

    def __str__(self) -> str:
        return str(self.value)
