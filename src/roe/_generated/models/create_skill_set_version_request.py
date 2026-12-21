from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.create_skill_set_version_request_file_changes_item import CreateSkillSetVersionRequestFileChangesItem
  from ..models.skill_file_request import SkillFileRequest





T = TypeVar("T", bound="CreateSkillSetVersionRequest")



@_attrs_define
class CreateSkillSetVersionRequest:
    """ Create a new (full) version of an existing skill set.

        Attributes:
            files (list[SkillFileRequest]): The complete file set for this new version.
            version_name (str | Unset): Version name (auto-generated if not provided).
            base_version_id (UUID | Unset): ID of the version this was derived from.
            summary (str | Unset): What this version changed and why, in plain language. Default: ''.
            file_changes (list[CreateSkillSetVersionRequestFileChangesItem] | Unset): Per-file walkthrough: [{path, status,
                note, added_lines, removed_lines}]. status is created, edited, or untouched.
     """

    files: list[SkillFileRequest]
    version_name: str | Unset = UNSET
    base_version_id: UUID | Unset = UNSET
    summary: str | Unset = ''
    file_changes: list[CreateSkillSetVersionRequestFileChangesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.create_skill_set_version_request_file_changes_item import CreateSkillSetVersionRequestFileChangesItem # noqa: PLC0415
        from ..models.skill_file_request import SkillFileRequest # noqa: PLC0415
        files = []
        for files_item_data in self.files:
            files_item = files_item_data.to_dict()
            files.append(files_item)



        version_name = self.version_name

        base_version_id: str | Unset = UNSET
        if not isinstance(self.base_version_id, Unset):
            base_version_id = str(self.base_version_id)

        summary = self.summary

        file_changes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.file_changes, Unset):
            file_changes = []
            for file_changes_item_data in self.file_changes:
                file_changes_item = file_changes_item_data.to_dict()
                file_changes.append(file_changes_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "files": files,
        })
        if version_name is not UNSET:
            field_dict["version_name"] = version_name
        if base_version_id is not UNSET:
            field_dict["base_version_id"] = base_version_id
        if summary is not UNSET:
            field_dict["summary"] = summary
        if file_changes is not UNSET:
            field_dict["file_changes"] = file_changes

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.create_skill_set_version_request_file_changes_item import CreateSkillSetVersionRequestFileChangesItem # noqa: PLC0415
        from ..models.skill_file_request import SkillFileRequest # noqa: PLC0415
        d = dict(src_dict)
        files = []
        _files = d.pop("files")
        for files_item_data in (_files):
            files_item = SkillFileRequest.from_dict(files_item_data)



            files.append(files_item)


        version_name = d.pop("version_name", UNSET)

        _base_version_id = d.pop("base_version_id", UNSET)
        base_version_id: UUID | Unset
        if isinstance(_base_version_id,  Unset):
            base_version_id = UNSET
        else:
            base_version_id = UUID(_base_version_id)




        summary = d.pop("summary", UNSET)

        _file_changes = d.pop("file_changes", UNSET)
        file_changes: list[CreateSkillSetVersionRequestFileChangesItem] | Unset = UNSET
        if _file_changes is not UNSET:
            file_changes = []
            for file_changes_item_data in _file_changes:
                file_changes_item = CreateSkillSetVersionRequestFileChangesItem.from_dict(file_changes_item_data)



                file_changes.append(file_changes_item)


        create_skill_set_version_request = cls(
            files=files,
            version_name=version_name,
            base_version_id=base_version_id,
            summary=summary,
            file_changes=file_changes,
        )


        create_skill_set_version_request.additional_properties = d
        return create_skill_set_version_request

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
