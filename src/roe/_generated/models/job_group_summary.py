from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.gate_outcome_enum import GateOutcomeEnum
from ..models.kind_enum import KindEnum
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="JobGroupSummary")



@_attrs_define
class JobGroupSummary:
    """ The jobs of one workflow run or one support conversation, as one row.

        Attributes:
            id (UUID): Pass as `group_id` to list the group's jobs
            kind (KindEnum): * `workflow_run` - workflow_run
                * `conversation` - conversation
            label (str): The workflow and short run ID ("Customer review · Run 7c2e91d4"), or the channel and ticket number
                ("Zendesk #4567")
            job_count (int): The group's jobs for this job's agent
            failed_count (int): How many of those jobs failed
            status_code (int | None): A workflow run's status code
            verdict (None | str): A workflow run's final verdict, once the wait for customer reply its result comes from has
                ended
            case_outcome (GateOutcomeEnum | None): How the case of the wait for customer reply a workflow run's result comes
                from ended. Null while it waits, for runs without one, and for conversations.

                * `resolved` - resolved
                * `no_response` - no_response
                * `round_limit` - round_limit
                * `cancelled` - cancelled
                * `expired` - expired
            phase (None | str): A conversation's phase: conversation, investigation_triggered, actioned or auto_closed
            workflow_id (None | UUID):
            workflow_name (None | str):
            run_id (None | UUID):
            session_id (None | UUID):
            support_agent_id (None | UUID): The support agent whose conversation it is
     """

    id: UUID
    kind: KindEnum
    label: str
    job_count: int
    failed_count: int
    status_code: int | None
    verdict: None | str
    case_outcome: GateOutcomeEnum | None
    phase: None | str
    workflow_id: None | UUID
    workflow_name: None | str
    run_id: None | UUID
    session_id: None | UUID
    support_agent_id: None | UUID
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        kind = self.kind.value

        label = self.label

        job_count = self.job_count

        failed_count = self.failed_count

        status_code: int | None
        status_code = self.status_code

        verdict: None | str
        verdict = self.verdict

        case_outcome: None | str
        if isinstance(self.case_outcome, GateOutcomeEnum):
            case_outcome = self.case_outcome.value
        else:
            case_outcome = self.case_outcome

        phase: None | str
        phase = self.phase

        workflow_id: None | str
        if isinstance(self.workflow_id, UUID):
            workflow_id = str(self.workflow_id)
        else:
            workflow_id = self.workflow_id

        workflow_name: None | str
        workflow_name = self.workflow_name

        run_id: None | str
        if isinstance(self.run_id, UUID):
            run_id = str(self.run_id)
        else:
            run_id = self.run_id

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
            "id": id,
            "kind": kind,
            "label": label,
            "job_count": job_count,
            "failed_count": failed_count,
            "status_code": status_code,
            "verdict": verdict,
            "case_outcome": case_outcome,
            "phase": phase,
            "workflow_id": workflow_id,
            "workflow_name": workflow_name,
            "run_id": run_id,
            "session_id": session_id,
            "support_agent_id": support_agent_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        kind = KindEnum(d.pop("kind"))




        label = d.pop("label")

        job_count = d.pop("job_count")

        failed_count = d.pop("failed_count")

        def _parse_status_code(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        status_code = _parse_status_code(d.pop("status_code"))


        def _parse_verdict(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        verdict = _parse_verdict(d.pop("verdict"))


        def _parse_case_outcome(data: object) -> GateOutcomeEnum | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                case_outcome_type_0 = GateOutcomeEnum(data)



                return case_outcome_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(GateOutcomeEnum | None, data)

        case_outcome = _parse_case_outcome(d.pop("case_outcome"))


        def _parse_phase(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        phase = _parse_phase(d.pop("phase"))


        def _parse_workflow_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                workflow_id_type_0 = UUID(data)



                return workflow_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        workflow_id = _parse_workflow_id(d.pop("workflow_id"))


        def _parse_workflow_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        workflow_name = _parse_workflow_name(d.pop("workflow_name"))


        def _parse_run_id(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                run_id_type_0 = UUID(data)



                return run_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        run_id = _parse_run_id(d.pop("run_id"))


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


        job_group_summary = cls(
            id=id,
            kind=kind,
            label=label,
            job_count=job_count,
            failed_count=failed_count,
            status_code=status_code,
            verdict=verdict,
            case_outcome=case_outcome,
            phase=phase,
            workflow_id=workflow_id,
            workflow_name=workflow_name,
            run_id=run_id,
            session_id=session_id,
            support_agent_id=support_agent_id,
        )


        job_group_summary.additional_properties = d
        return job_group_summary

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
