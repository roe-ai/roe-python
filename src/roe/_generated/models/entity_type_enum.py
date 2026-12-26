from enum import StrEnum

class EntityTypeEnum(StrEnum):
    ADDRESS = "address"
    COMPANY = "company"
    CUSTOMER = "customer"
    DEVICE = "device"
    DOMAIN = "domain"
    EMAIL = "email"
    IP_ADDRESS = "ip_address"
    MERCHANT = "merchant"
    PAYMENT_METHOD = "payment_method"
    PERSON = "person"
    PHONE = "phone"

    def __str__(self) -> str:
        return str(self.value)
