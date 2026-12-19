from enum import Enum

class OnEnum(str, Enum):
    APPROVAL = "approval"
    CUSTOMER_REPLY = "customer_reply"
    REVIEW = "review"

    def __str__(self) -> str:
        return str(self.value)
