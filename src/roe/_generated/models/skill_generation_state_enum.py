from enum import StrEnum

class SkillGenerationStateEnum(StrEnum):
    FAILED = "failed"
    GENERATING = "generating"

    def __str__(self) -> str:
        return str(self.value)
