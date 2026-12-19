from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.on_enum import OnEnum
from dateutil.parser import isoparse
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="WorkflowRunWaiting")



@_attrs_define
class WorkflowRunWaiting:
    """ 
        Attributes:
            on (OnEnum): * `approval` - approval
                * `review` - review
                * `customer_reply` - customer_reply
            since (datetime.datetime): When it started waiting.
            gate_id (UUID): The gate holding the run.
            session_id (None | UUID): For a customer reply: the support conversation, once it exists.
            support_agent_id (None | UUID): For a customer reply: the support agent handling the conversation.
     """

    on: OnEnum
    since: datetime.datetime
    gate_id: UUID
    session_id: None | UUID
    support_agent_id: None | UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        on = self.on.value

        since = self.since.isoformat()

        gate_id = str(self.gate_id)

        session_id: None | str
        if isinstance(self.session_id, UUID):
            session_id = str(self.session_id)
        else:
            session_id = self.session_id

        support_agent_id: None | str
        if isinstance(self.support_agent_id, UUID):
            support_agent_id = str(self.support_agent_id)
        else:
            support_agent_id = self.support_agent_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "on": on,
            "since": since,
            "gate_id": gate_id,
            "session_id": session_id,
            "support_agent_id": support_agent_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        on = OnEnum(d.pop("on"))




        since = isoparse(d.pop("since"))




        gate_id = UUID(d.pop("gate_id"))




        def _parse_session_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                session_id_type_0 = UUID(data)



                return session_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        session_id = _parse_session_id(d.pop("session_id"))


        def _parse_support_agent_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                support_agent_id_type_0 = UUID(data)



                return support_agent_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        support_agent_id = _parse_support_agent_id(d.pop("support_agent_id"))


        workflow_run_waiting = cls(
            on=on,
            since=since,
            gate_id=gate_id,
            session_id=session_id,
            support_agent_id=support_agent_id,
        )


        workflow_run_waiting.additional_properties = d
        return workflow_run_waiting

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
