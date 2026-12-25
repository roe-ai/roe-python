from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.health_enum import HealthEnum
from ..models.lifecycle_enum import LifecycleEnum
from ..models.status_enum import StatusEnum
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.connection_auth_config import ConnectionAuthConfig
  from ..models.connection_dynamic_inputs import ConnectionDynamicInputs
  from ..models.website_sign_in import WebsiteSignIn





T = TypeVar("T", bound="Connection")



@_attrs_define
class Connection:
    """ Serializer for Connection model.
    Returns:
    - config: Non-sensitive config from DB
    - auth_config: Public auth metadata and *_configured indicators (never secrets)

        Attributes:
            id (UUID):
            user (int | None):
            organization (UUID):
            connector_type (str):
            connector_display_name (str): Get the display name for the connector type.
            name (str):
            credentials_configured (bool):
            dynamic_inputs (ConnectionDynamicInputs):
            dynamic_input_test_disabled_reason (None | str):
            auth_config (ConnectionAuthConfig):
            browser_session_expires_at (datetime.datetime | None):
            website_sign_in (None | WebsiteSignIn): The sign-in Roe keeps for a connection that signs in to the vendor's
                website; null for other connections.
            health (HealthEnum): * `connecting` - Connecting
                * `sign_in_required` - Sign-in required
                * `expired` - Expired
                * `needs_attention` - Needs attention
                * `failed` - Failed
                * `connected` - Connected
                * `unknown` - Unknown
            apis_going_away (int): How many of its APIs that are on the vendor says are going away. Turning one off ends its
                notice.
            apis_broken (int): How many of its APIs that are on fail when agents use them, with no stand-in answering for
                them.
            apis_on_stand_in (int): How many of its hand-coded reads that are on are broken, with a stand-in from the
                vendor's spec answering for them.
            apis_used (bool): Whether agents have used any of its APIs that are on, so their health says more than a check
                of the connection that never ran.
            last_verified_at (datetime.datetime | None):
            credentials_expire_at (datetime.datetime | None):
            account_label (str):
            vendor_name (str):
            vendor_logo_url (str):
            discovery_run (None | UUID): The discovery run that found the way the connection signs in, or null when it signs
                in another way.
            apis_discovery_run (None | UUID): The discovery run the connection's APIs last came from, or null when Roe
                didn't discover them.
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            description (str | Unset):
            config (Any | Unset):
            status (StatusEnum | Unset): * `active` - Active
                * `error` - Error
            auto_test_reads (bool | Unset):
            lifecycle (LifecycleEnum | Unset): * `active` - Active
                * `archived` - Archived
                * `disconnected` - Disconnected
     """

    id: UUID
    user: int | None
    organization: UUID
    connector_type: str
    connector_display_name: str
    name: str
    credentials_configured: bool
    dynamic_inputs: ConnectionDynamicInputs
    dynamic_input_test_disabled_reason: None | str
    auth_config: ConnectionAuthConfig
    browser_session_expires_at: datetime.datetime | None
    website_sign_in: None | WebsiteSignIn
    health: HealthEnum
    apis_going_away: int
    apis_broken: int
    apis_on_stand_in: int
    apis_used: bool
    last_verified_at: datetime.datetime | None
    credentials_expire_at: datetime.datetime | None
    account_label: str
    vendor_name: str
    vendor_logo_url: str
    discovery_run: None | UUID
    apis_discovery_run: None | UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime
    description: str | Unset = UNSET
    config: Any | Unset = UNSET
    status: StatusEnum | Unset = UNSET
    auto_test_reads: bool | Unset = UNSET
    lifecycle: LifecycleEnum | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.connection_auth_config import ConnectionAuthConfig # noqa: PLC0415
        from ..models.connection_dynamic_inputs import ConnectionDynamicInputs # noqa: PLC0415
        from ..models.website_sign_in import WebsiteSignIn # noqa: PLC0415
        id = str(self.id)

        user: int | None
        user = self.user

        organization = str(self.organization)

        connector_type = self.connector_type

        connector_display_name = self.connector_display_name

        name = self.name

        credentials_configured = self.credentials_configured

        dynamic_inputs = self.dynamic_inputs.to_dict()

        dynamic_input_test_disabled_reason: None | str
        dynamic_input_test_disabled_reason = self.dynamic_input_test_disabled_reason

        auth_config = self.auth_config.to_dict()

        browser_session_expires_at: None | str
        if isinstance(self.browser_session_expires_at, datetime.datetime):
            browser_session_expires_at = self.browser_session_expires_at.isoformat()
        else:
            browser_session_expires_at = self.browser_session_expires_at

        website_sign_in: dict[str, Any] | None
        if isinstance(self.website_sign_in, WebsiteSignIn):
            website_sign_in = self.website_sign_in.to_dict()
        else:
            website_sign_in = self.website_sign_in

        health = self.health.value

        apis_going_away = self.apis_going_away

        apis_broken = self.apis_broken

        apis_on_stand_in = self.apis_on_stand_in

        apis_used = self.apis_used

        last_verified_at: None | str
        if isinstance(self.last_verified_at, datetime.datetime):
            last_verified_at = self.last_verified_at.isoformat()
        else:
            last_verified_at = self.last_verified_at

        credentials_expire_at: None | str
        if isinstance(self.credentials_expire_at, datetime.datetime):
            credentials_expire_at = self.credentials_expire_at.isoformat()
        else:
            credentials_expire_at = self.credentials_expire_at

        account_label = self.account_label

        vendor_name = self.vendor_name

        vendor_logo_url = self.vendor_logo_url

        discovery_run: None | str
        if isinstance(self.discovery_run, UUID):
            discovery_run = str(self.discovery_run)
        else:
            discovery_run = self.discovery_run

        apis_discovery_run: None | str
        if isinstance(self.apis_discovery_run, UUID):
            apis_discovery_run = str(self.apis_discovery_run)
        else:
            apis_discovery_run = self.apis_discovery_run

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        description = self.description

        config = self.config

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value


        auto_test_reads = self.auto_test_reads

        lifecycle: str | Unset = UNSET
        if not isinstance(self.lifecycle, Unset):
            lifecycle = self.lifecycle.value



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "user": user,
            "organization": organization,
            "connector_type": connector_type,
            "connector_display_name": connector_display_name,
            "name": name,
            "credentials_configured": credentials_configured,
            "dynamic_inputs": dynamic_inputs,
            "dynamic_input_test_disabled_reason": dynamic_input_test_disabled_reason,
            "auth_config": auth_config,
            "browser_session_expires_at": browser_session_expires_at,
            "website_sign_in": website_sign_in,
            "health": health,
            "apis_going_away": apis_going_away,
            "apis_broken": apis_broken,
            "apis_on_stand_in": apis_on_stand_in,
            "apis_used": apis_used,
            "last_verified_at": last_verified_at,
            "credentials_expire_at": credentials_expire_at,
            "account_label": account_label,
            "vendor_name": vendor_name,
            "vendor_logo_url": vendor_logo_url,
            "discovery_run": discovery_run,
            "apis_discovery_run": apis_discovery_run,
            "created_at": created_at,
            "updated_at": updated_at,
        })
        if description is not UNSET:
            field_dict["description"] = description
        if config is not UNSET:
            field_dict["config"] = config
        if status is not UNSET:
            field_dict["status"] = status
        if auto_test_reads is not UNSET:
            field_dict["auto_test_reads"] = auto_test_reads
        if lifecycle is not UNSET:
            field_dict["lifecycle"] = lifecycle

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_auth_config import ConnectionAuthConfig # noqa: PLC0415
        from ..models.connection_dynamic_inputs import ConnectionDynamicInputs # noqa: PLC0415
        from ..models.website_sign_in import WebsiteSignIn # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_user(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        user = _parse_user(d.pop("user"))


        organization = UUID(d.pop("organization"))




        connector_type = d.pop("connector_type")

        connector_display_name = d.pop("connector_display_name")

        name = d.pop("name")

        credentials_configured = d.pop("credentials_configured")

        dynamic_inputs = ConnectionDynamicInputs.from_dict(d.pop("dynamic_inputs"))




        def _parse_dynamic_input_test_disabled_reason(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        dynamic_input_test_disabled_reason = _parse_dynamic_input_test_disabled_reason(d.pop("dynamic_input_test_disabled_reason"))


        auth_config = ConnectionAuthConfig.from_dict(d.pop("auth_config"))




        def _parse_browser_session_expires_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                browser_session_expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return browser_session_expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        browser_session_expires_at = _parse_browser_session_expires_at(d.pop("browser_session_expires_at"))


        def _parse_website_sign_in(data: object) -> None | WebsiteSignIn:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                website_sign_in_type_0 = WebsiteSignIn.from_dict(data)



                return website_sign_in_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebsiteSignIn, data)

        website_sign_in = _parse_website_sign_in(d.pop("website_sign_in"))


        health = HealthEnum(d.pop("health"))




        apis_going_away = d.pop("apis_going_away")

        apis_broken = d.pop("apis_broken")

        apis_on_stand_in = d.pop("apis_on_stand_in")

        apis_used = d.pop("apis_used")

        def _parse_last_verified_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_verified_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_verified_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_verified_at = _parse_last_verified_at(d.pop("last_verified_at"))


        def _parse_credentials_expire_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                credentials_expire_at_type_0 = datetime.datetime.fromisoformat(data)



                return credentials_expire_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        credentials_expire_at = _parse_credentials_expire_at(d.pop("credentials_expire_at"))


        account_label = d.pop("account_label")

        vendor_name = d.pop("vendor_name")

        vendor_logo_url = d.pop("vendor_logo_url")

        def _parse_discovery_run(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                discovery_run_type_0 = UUID(data)



                return discovery_run_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        discovery_run = _parse_discovery_run(d.pop("discovery_run"))


        def _parse_apis_discovery_run(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                apis_discovery_run_type_0 = UUID(data)



                return apis_discovery_run_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        apis_discovery_run = _parse_apis_discovery_run(d.pop("apis_discovery_run"))


        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))




        description = d.pop("description", UNSET)

        config = d.pop("config", UNSET)

        _status = d.pop("status", UNSET)
        status: StatusEnum | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = StatusEnum(_status)




        auto_test_reads = d.pop("auto_test_reads", UNSET)

        _lifecycle = d.pop("lifecycle", UNSET)
        lifecycle: LifecycleEnum | Unset
        if isinstance(_lifecycle,  Unset):
            lifecycle = UNSET
        else:
            lifecycle = LifecycleEnum(_lifecycle)




        connection = cls(
            id=id,
            user=user,
            organization=organization,
            connector_type=connector_type,
            connector_display_name=connector_display_name,
            name=name,
            credentials_configured=credentials_configured,
            dynamic_inputs=dynamic_inputs,
            dynamic_input_test_disabled_reason=dynamic_input_test_disabled_reason,
            auth_config=auth_config,
            browser_session_expires_at=browser_session_expires_at,
            website_sign_in=website_sign_in,
            health=health,
            apis_going_away=apis_going_away,
            apis_broken=apis_broken,
            apis_on_stand_in=apis_on_stand_in,
            apis_used=apis_used,
            last_verified_at=last_verified_at,
            credentials_expire_at=credentials_expire_at,
            account_label=account_label,
            vendor_name=vendor_name,
            vendor_logo_url=vendor_logo_url,
            discovery_run=discovery_run,
            apis_discovery_run=apis_discovery_run,
            created_at=created_at,
            updated_at=updated_at,
            description=description,
            config=config,
            status=status,
            auto_test_reads=auto_test_reads,
            lifecycle=lifecycle,
        )


        connection.additional_properties = d
        return connection

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
