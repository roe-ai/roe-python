from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CreateSkillSet")



@_attrs_define
class CreateSkillSet:
    """ Create a new skill set. Its version 0 is always the base skill.

    Every set starts from the same built-in base content; customization happens
    by creating a new version on top of it (``POST .../versions/``), which is
    also what makes the edit downloadable and rollback-able.

        Attributes:
            id (UUID):
            name (str):
            organization_id (UUID):
            current_version_id (None | UUID):
            created_at (datetime.datetime):
            updated_at (datetime.datetime):
            description (str | Unset):
            knowledge_base_key_id (None | Unset | UUID):
     """

    id: UUID
    name: str
    organization_id: UUID
    current_version_id: None | UUID
    created_at: datetime.datetime
    updated_at: datetime.datetime
    description: str | Unset = UNSET
    knowledge_base_key_id: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name = self.name

        organization_id = str(self.organization_id)

        current_version_id: None | str
        if isinstance(self.current_version_id, UUID):
            current_version_id = str(self.current_version_id)
        else:
            current_version_id = self.current_version_id

        created_at = self.created_at.isoformat()

        updated_at = self.updated_at.isoformat()

        description = self.description

        knowledge_base_key_id: None | str | Unset
        if isinstance(self.knowledge_base_key_id, Unset):
            knowledge_base_key_id = UNSET
        elif isinstance(self.knowledge_base_key_id, UUID):
            knowledge_base_key_id = str(self.knowledge_base_key_id)
        else:
            knowledge_base_key_id = self.knowledge_base_key_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "organization_id": organization_id,
            "current_version_id": current_version_id,
            "created_at": created_at,
            "updated_at": updated_at,
        })
        if description is not UNSET:
            field_dict["description"] = description
        if knowledge_base_key_id is not UNSET:
            field_dict["knowledge_base_key_id"] = knowledge_base_key_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        organization_id = UUID(d.pop("organization_id"))




        def _parse_current_version_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                current_version_id_type_0 = UUID(data)



                return current_version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        current_version_id = _parse_current_version_id(d.pop("current_version_id"))


        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        updated_at = datetime.datetime.fromisoformat(d.pop("updated_at"))




        description = d.pop("description", UNSET)

        def _parse_knowledge_base_key_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                knowledge_base_key_id_type_0 = UUID(data)



                return knowledge_base_key_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        knowledge_base_key_id = _parse_knowledge_base_key_id(d.pop("knowledge_base_key_id", UNSET))


        create_skill_set = cls(
            id=id,
            name=name,
            organization_id=organization_id,
            current_version_id=current_version_id,
            created_at=created_at,
            updated_at=updated_at,
            description=description,
            knowledge_base_key_id=knowledge_base_key_id,
        )


        create_skill_set.additional_properties = d
        return create_skill_set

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
