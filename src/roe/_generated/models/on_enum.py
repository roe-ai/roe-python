from enum import StrEnum

class OnEnum(StrEnum):
    APPROVAL = "approval"
    CUSTOMER_REPLY = "customer_reply"
    REVIEW = "review"

    def __str__(self) -> str:
        return str(self.value)
