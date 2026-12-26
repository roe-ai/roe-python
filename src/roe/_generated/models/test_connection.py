from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.connection_authentication_checks import ConnectionAuthenticationChecks





T = TypeVar("T", bound="TestConnection")



@_attrs_define
class TestConnection:
    """ Serializer for connection test response.

        Attributes:
            success (bool):
            message (str):
            tested_at (datetime.datetime):
            checks (ConnectionAuthenticationChecks | Unset):
            proves_credentials (bool | Unset): False when a pass shows only that the service answered, not that the
                credentials work. True when there are none to check.
     """

    success: bool
    message: str
    tested_at: datetime.datetime
    checks: ConnectionAuthenticationChecks | Unset = UNSET
    proves_credentials: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.connection_authentication_checks import ConnectionAuthenticationChecks # noqa: PLC0415
        success = self.success

        message = self.message

        tested_at = self.tested_at.isoformat()

        checks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.checks, Unset):
            checks = self.checks.to_dict()

        proves_credentials = self.proves_credentials


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "success": success,
            "message": message,
            "tested_at": tested_at,
        })
        if checks is not UNSET:
            field_dict["checks"] = checks
        if proves_credentials is not UNSET:
            field_dict["proves_credentials"] = proves_credentials

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connection_authentication_checks import ConnectionAuthenticationChecks # noqa: PLC0415
        d = dict(src_dict)
        success = d.pop("success")

        message = d.pop("message")

        tested_at = datetime.datetime.fromisoformat(d.pop("tested_at"))




        _checks = d.pop("checks", UNSET)
        checks: ConnectionAuthenticationChecks | Unset
        if isinstance(_checks,  Unset):
            checks = UNSET
        else:
            checks = ConnectionAuthenticationChecks.from_dict(_checks)




        proves_credentials = d.pop("proves_credentials", UNSET)

        test_connection = cls(
            success=success,
            message=message,
            tested_at=tested_at,
            checks=checks,
            proves_credentials=proves_credentials,
        )


        test_connection.additional_properties = d
        return test_connection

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
