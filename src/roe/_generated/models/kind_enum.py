from enum import StrEnum

class KindEnum(StrEnum):
    CONVERSATION = "conversation"
    WORKFLOW_RUN = "workflow_run"

    def __str__(self) -> str:
        return str(self.value)
