from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.website_sign_in_status_enum import WebsiteSignInStatusEnum






T = TypeVar("T", bound="WebsiteSignIn")



@_attrs_define
class WebsiteSignIn:
    """ 
        Attributes:
            status (WebsiteSignInStatusEnum): * `ready` - Ready
                * `signing_in` - Signing in
                * `signed_out` - Signed out
                * `needs_person` - Needs a person
            site (str):
            reason (str):
     """

    status: WebsiteSignInStatusEnum
    site: str
    reason: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        status = self.status.value

        site = self.site

        reason = self.reason


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
            "site": site,
            "reason": reason,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = WebsiteSignInStatusEnum(d.pop("status"))




        site = d.pop("site")

        reason = d.pop("reason")

        website_sign_in = cls(
            status=status,
            site=site,
            reason=reason,
        )


        website_sign_in.additional_properties = d
        return website_sign_in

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
