from enum import StrEnum

class StatusEnum(StrEnum):
    ACTIVE = "active"
    ERROR = "error"

    def __str__(self) -> str:
        return str(self.value)
