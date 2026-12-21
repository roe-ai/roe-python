from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.gate_kind import GateKind
from ..types import UNSET, Unset
from typing import cast
from typing import Literal, cast

if TYPE_CHECKING:
  from ..models.agent_step import AgentStep
  from ..models.connection_step import ConnectionStep
  from ..models.customer_reply_settings import CustomerReplySettings
  from ..models.edit_fields_step import EditFieldsStep
  from ..models.for_each_block import ForEachBlock
  from ..models.if_block import IfBlock
  from ..models.merge_step import MergeStep
  from ..models.parallel_block import ParallelBlock





T = TypeVar("T", bound="ApprovalBlock")



@_attrs_define
class ApprovalBlock:
    """ Steps that run once the gate opens on an agent step's result: the step
    just before, or the one ``source`` names.

        Attributes:
            id (str):
            kind (Literal['approval']):  Default: 'approval'.
            steps (list[AgentStep | ApprovalBlock | ConnectionStep | EditFieldsStep | ForEachBlock | IfBlock | MergeStep |
                ParallelBlock]):
            approval (GateKind | Unset): What opens a gate: an org admin's explicit approval (manual), the
                reviewer's verdict decision on the source agent's result (feedback), or a
                customer's case decided over a support conversation (customer_reply).
            source (None | str | Unset):
            customer_reply (CustomerReplySettings | None | Unset):
     """

    id: str
    steps: list[AgentStep | ApprovalBlock | ConnectionStep | EditFieldsStep | ForEachBlock | IfBlock | MergeStep | ParallelBlock]
    kind: Literal['approval'] = 'approval'
    approval: GateKind | Unset = UNSET
    source: None | str | Unset = UNSET
    customer_reply: CustomerReplySettings | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_step import AgentStep # noqa: PLC0415
        from ..models.connection_step import ConnectionStep # noqa: PLC0415
        from ..models.customer_reply_settings import CustomerReplySettings # noqa: PLC0415
        from ..models.edit_fields_step import EditFieldsStep # noqa: PLC0415
        from ..models.for_each_block import ForEachBlock # noqa: PLC0415
        from ..models.if_block import IfBlock # noqa: PLC0415
        from ..models.merge_step import MergeStep # noqa: PLC0415
        from ..models.parallel_block import ParallelBlock # noqa: PLC0415
        id = self.id

        kind = self.kind

        steps = []
        for steps_item_data in self.steps:
            steps_item: dict[str, Any]
            if isinstance(steps_item_data, AgentStep):
                steps_item = steps_item_data.to_dict()
            elif isinstance(steps_item_data, ConnectionStep):
                steps_item = steps_item_data.to_dict()
            elif isinstance(steps_item_data, EditFieldsStep):
                steps_item = steps_item_data.to_dict()
            elif isinstance(steps_item_data, MergeStep):
                steps_item = steps_item_data.to_dict()
            elif isinstance(steps_item_data, IfBlock):
                steps_item = steps_item_data.to_dict()
            elif isinstance(steps_item_data, ForEachBlock):
                steps_item = steps_item_data.to_dict()
            elif isinstance(steps_item_data, ApprovalBlock):
                steps_item = steps_item_data.to_dict()
            else:
                steps_item = steps_item_data.to_dict()

            steps.append(steps_item)



        approval: str | Unset = UNSET
        if not isinstance(self.approval, Unset):
            approval = self.approval.value


        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        customer_reply: dict[str, Any] | None | Unset
        if isinstance(self.customer_reply, Unset):
            customer_reply = UNSET
        elif isinstance(self.customer_reply, CustomerReplySettings):
            customer_reply = self.customer_reply.to_dict()
        else:
            customer_reply = self.customer_reply


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "kind": kind,
            "steps": steps,
        })
        if approval is not UNSET:
            field_dict["approval"] = approval
        if source is not UNSET:
            field_dict["source"] = source
        if customer_reply is not UNSET:
            field_dict["customer_reply"] = customer_reply

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_step import AgentStep # noqa: PLC0415
        from ..models.connection_step import ConnectionStep # noqa: PLC0415
        from ..models.customer_reply_settings import CustomerReplySettings # noqa: PLC0415
        from ..models.edit_fields_step import EditFieldsStep # noqa: PLC0415
        from ..models.for_each_block import ForEachBlock # noqa: PLC0415
        from ..models.if_block import IfBlock # noqa: PLC0415
        from ..models.merge_step import MergeStep # noqa: PLC0415
        from ..models.parallel_block import ParallelBlock # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        kind = cast(Literal['approval'] , d.pop("kind"))
        if kind != 'approval':
            raise ValueError(f"kind must match const 'approval', got '{kind}'")

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in (_steps):
            def _parse_steps_item(data: object) -> AgentStep | ApprovalBlock | ConnectionStep | EditFieldsStep | ForEachBlock | IfBlock | MergeStep | ParallelBlock:
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    steps_item_type_0 = AgentStep.from_dict(data)



                    return steps_item_type_0
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    steps_item_type_1 = ConnectionStep.from_dict(data)



                    return steps_item_type_1
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    steps_item_type_2 = EditFieldsStep.from_dict(data)



                    return steps_item_type_2
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    steps_item_type_3 = MergeStep.from_dict(data)



                    return steps_item_type_3
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    steps_item_type_4 = IfBlock.from_dict(data)



                    return steps_item_type_4
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    steps_item_type_5 = ForEachBlock.from_dict(data)



                    return steps_item_type_5
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                try:
                    if not isinstance(data, dict):
                        raise TypeError()
                    steps_item_type_6 = ApprovalBlock.from_dict(data)



                    return steps_item_type_6
                except (TypeError, ValueError, AttributeError, KeyError):
                    pass
                if not isinstance(data, dict):
                    raise TypeError()
                steps_item_type_7 = ParallelBlock.from_dict(data)



                return steps_item_type_7

            steps_item = _parse_steps_item(steps_item_data)

            steps.append(steps_item)


        _approval = d.pop("approval", UNSET)
        approval: GateKind | Unset
        if isinstance(_approval,  Unset):
            approval = UNSET
        else:
            approval = GateKind(_approval)




        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        def _parse_customer_reply(data: object) -> CustomerReplySettings | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                customer_reply_type_0 = CustomerReplySettings.from_dict(data)



                return customer_reply_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CustomerReplySettings | None | Unset, data)

        customer_reply = _parse_customer_reply(d.pop("customer_reply", UNSET))


        approval_block = cls(
            id=id,
            kind=kind,
            steps=steps,
            approval=approval,
            source=source,
            customer_reply=customer_reply,
        )

        return approval_block

