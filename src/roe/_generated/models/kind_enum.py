from enum import Enum

class KindEnum(str, Enum):
    CONVERSATION = "conversation"
    WORKFLOW_RUN = "workflow_run"

    def __str__(self) -> str:
        return str(self.value)
