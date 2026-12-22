from enum import StrEnum

class ReviewStateEnum(StrEnum):
    AGREED = "agreed"
    DISAGREED = "disagreed"
    UNREVIEWED = "unreviewed"

    def __str__(self) -> str:
        return str(self.value)
