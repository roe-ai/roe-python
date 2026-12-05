from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset







T = TypeVar("T", bound="AgentExecutionRequestMetadataType0")



@_attrs_define
class AgentExecutionRequestMetadataType0:
    """ Optional metadata stored as-is on the created agent job. A JSON-encoded object string is also accepted; null is
    treated the same as omitting the field (empty metadata). Keys starting with `_roe` are refused. A run that reuses a
    cached job leaves that job's metadata as it is. Only honored by the single-run endpoints — when this object is an
    item of the run-async-many `inputs` list, `metadata` is ignored.

     """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        
        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agent_execution_request_metadata_type_0 = cls(
        )


        agent_execution_request_metadata_type_0.additional_properties = d
        return agent_execution_request_metadata_type_0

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
