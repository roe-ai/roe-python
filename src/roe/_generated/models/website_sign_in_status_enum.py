from enum import StrEnum

class WebsiteSignInStatusEnum(StrEnum):
    NEEDS_PERSON = "needs_person"
    READY = "ready"
    SIGNED_OUT = "signed_out"
    SIGNING_IN = "signing_in"

    def __str__(self) -> str:
        return str(self.value)
