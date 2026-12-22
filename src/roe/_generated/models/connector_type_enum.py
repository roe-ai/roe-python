from enum import StrEnum

class ConnectorTypeEnum(StrEnum):
    ALLOY = "alloy"
    CHECKOUT_COM = "checkout_com"
    CUSTOM_API = "custom_api"
    CUSTOM_MCP = "custom_mcp"
    GOOGLE_DOCS = "google_docs"
    GOOGLE_DRIVE = "google_drive"
    GOOGLE_SHEETS = "google_sheets"
    INTERCOM = "intercom"
    LEXIS_NEXIS = "lexis_nexis"
    METABASE = "metabase"
    PLAID = "plaid"
    S3 = "s3"
    SALESFORCE = "salesforce"
    SARDINE = "sardine"
    SHAREPOINT = "sharepoint"
    SHIELD = "shield"
    SHIELD_API = "shield_api"
    SHIELD_ENGAGE = "shield_engage"
    SIFT = "sift"
    SIFT_API = "sift_api"
    SLACK = "slack"
    SMTP = "smtp"
    SNOWFLAKE = "snowflake"
    SOCURE = "socure"
    STRIPE = "stripe"
    WEB_APPLICATION = "web_application"
    ZENDESK = "zendesk"

    def __str__(self) -> str:
        return str(self.value)
