from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.workflow_run_status_enum import WorkflowRunStatusEnum
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.workflow_run_waiting import WorkflowRunWaiting





T = TypeVar("T", bound="WorkflowRun")



@_attrs_define
class WorkflowRun:
    """ 
        Attributes:
            id (UUID):
            workflow_id (UUID):
            version_id (None | UUID):
            status (WorkflowRunStatusEnum): * `pending` - pending
                * `running` - running
                * `succeeded` - succeeded
                * `failed` - failed
                * `cancelled` - cancelled
            error_message (None | str):
            waiting (None | WorkflowRunWaiting): Set while a gate holds part of the run: what it waits on.
            created_at (datetime.datetime):
     """

    id: UUID
    workflow_id: UUID
    version_id: None | UUID
    status: WorkflowRunStatusEnum
    error_message: None | str
    waiting: None | WorkflowRunWaiting
    created_at: datetime.datetime
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.workflow_run_waiting import WorkflowRunWaiting # noqa: PLC0415
        id = str(self.id)

        workflow_id = str(self.workflow_id)

        version_id: None | str
        if isinstance(self.version_id, UUID):
            version_id = str(self.version_id)
        else:
            version_id = self.version_id

        status = self.status.value

        error_message: None | str
        error_message = self.error_message

        waiting: dict[str, Any] | None
        if isinstance(self.waiting, WorkflowRunWaiting):
            waiting = self.waiting.to_dict()
        else:
            waiting = self.waiting

        created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "workflow_id": workflow_id,
            "version_id": version_id,
            "status": status,
            "error_message": error_message,
            "waiting": waiting,
            "created_at": created_at,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.workflow_run_waiting import WorkflowRunWaiting # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        workflow_id = UUID(d.pop("workflow_id"))




        def _parse_version_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                version_id_type_0 = UUID(data)



                return version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        version_id = _parse_version_id(d.pop("version_id"))


        status = WorkflowRunStatusEnum(d.pop("status"))




        def _parse_error_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_message = _parse_error_message(d.pop("error_message"))


        def _parse_waiting(data: object) -> None | WorkflowRunWaiting:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                waiting_type_0 = WorkflowRunWaiting.from_dict(data)



                return waiting_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WorkflowRunWaiting, data)

        waiting = _parse_waiting(d.pop("waiting"))


        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        workflow_run = cls(
            id=id,
            workflow_id=workflow_id,
            version_id=version_id,
            status=status,
            error_message=error_message,
            waiting=waiting,
            created_at=created_at,
        )


        workflow_run.additional_properties = d
        return workflow_run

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
