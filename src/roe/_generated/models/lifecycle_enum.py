from enum import StrEnum

class LifecycleEnum(StrEnum):
    ACTIVE = "active"
    ARCHIVED = "archived"
    DISCONNECTED = "disconnected"

    def __str__(self) -> str:
        return str(self.value)
