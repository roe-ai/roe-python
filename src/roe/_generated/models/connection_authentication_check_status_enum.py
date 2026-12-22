from enum import StrEnum

class ConnectionAuthenticationCheckStatusEnum(StrEnum):
    FAILED = "failed"
    NOT_CONFIGURED = "not_configured"
    PASSED = "passed"
    UNSUPPORTED = "unsupported"

    def __str__(self) -> str:
        return str(self.value)
