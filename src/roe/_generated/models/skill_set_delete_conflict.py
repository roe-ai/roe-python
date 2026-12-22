from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.skill_set_dependent_agent_info import SkillSetDependentAgentInfo





T = TypeVar("T", bound="SkillSetDeleteConflict")



@_attrs_define
class SkillSetDeleteConflict:
    """ 409 body when a skill set cannot be deleted because agents reference it.

        Attributes:
            error (str):
            dependent_agents (list[SkillSetDependentAgentInfo]):
     """

    error: str
    dependent_agents: list[SkillSetDependentAgentInfo]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.skill_set_dependent_agent_info import SkillSetDependentAgentInfo # noqa: PLC0415
        error = self.error

        dependent_agents = []
        for dependent_agents_item_data in self.dependent_agents:
            dependent_agents_item = dependent_agents_item_data.to_dict()
            dependent_agents.append(dependent_agents_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "error": error,
            "dependent_agents": dependent_agents,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.skill_set_dependent_agent_info import SkillSetDependentAgentInfo # noqa: PLC0415
        d = dict(src_dict)
        error = d.pop("error")

        dependent_agents = []
        _dependent_agents = d.pop("dependent_agents")
        for dependent_agents_item_data in (_dependent_agents):
            dependent_agents_item = SkillSetDependentAgentInfo.from_dict(dependent_agents_item_data)



            dependent_agents.append(dependent_agents_item)


        skill_set_delete_conflict = cls(
            error=error,
            dependent_agents=dependent_agents,
        )


        skill_set_delete_conflict.additional_properties = d
        return skill_set_delete_conflict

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
