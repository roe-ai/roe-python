from enum import StrEnum

class ModeEnum(StrEnum):
    APPEND = "append"
    COMBINE = "combine"

    def __str__(self) -> str:
        return str(self.value)
