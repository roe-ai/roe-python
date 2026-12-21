from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.customer_reply_settings_case_data import CustomerReplySettingsCaseData





T = TypeVar("T", bound="CustomerReplySettings")



@_attrs_define
class CustomerReplySettings:
    """ Where a customer_reply gate waits, and when it stops waiting.

        Attributes:
            conversation_id (str):
            support_agent_id (str):
            case_data (CustomerReplySettingsCaseData | Unset):
            wait_days (int | Unset):  Default: 7.
            round_limit (int | Unset):  Default: 3.
            keep_waiting (list[str] | Unset):
            undecided_verdict (None | str | Unset):
     """

    conversation_id: str
    support_agent_id: str
    case_data: CustomerReplySettingsCaseData | Unset = UNSET
    wait_days: int | Unset = 7
    round_limit: int | Unset = 3
    keep_waiting: list[str] | Unset = UNSET
    undecided_verdict: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.customer_reply_settings_case_data import CustomerReplySettingsCaseData # noqa: PLC0415
        conversation_id = self.conversation_id

        support_agent_id = self.support_agent_id

        case_data: dict[str, Any] | Unset = UNSET
        if not isinstance(self.case_data, Unset):
            case_data = self.case_data.to_dict()

        wait_days = self.wait_days

        round_limit = self.round_limit

        keep_waiting: list[str] | Unset = UNSET
        if not isinstance(self.keep_waiting, Unset):
            keep_waiting = self.keep_waiting



        undecided_verdict: None | str | Unset
        if isinstance(self.undecided_verdict, Unset):
            undecided_verdict = UNSET
        else:
            undecided_verdict = self.undecided_verdict


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "conversation_id": conversation_id,
            "support_agent_id": support_agent_id,
        })
        if case_data is not UNSET:
            field_dict["case_data"] = case_data
        if wait_days is not UNSET:
            field_dict["wait_days"] = wait_days
        if round_limit is not UNSET:
            field_dict["round_limit"] = round_limit
        if keep_waiting is not UNSET:
            field_dict["keep_waiting"] = keep_waiting
        if undecided_verdict is not UNSET:
            field_dict["undecided_verdict"] = undecided_verdict

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.customer_reply_settings_case_data import CustomerReplySettingsCaseData # noqa: PLC0415
        d = dict(src_dict)
        conversation_id = d.pop("conversation_id")

        support_agent_id = d.pop("support_agent_id")

        _case_data = d.pop("case_data", UNSET)
        case_data: CustomerReplySettingsCaseData | Unset
        if isinstance(_case_data,  Unset):
            case_data = UNSET
        else:
            case_data = CustomerReplySettingsCaseData.from_dict(_case_data)




        wait_days = d.pop("wait_days", UNSET)

        round_limit = d.pop("round_limit", UNSET)

        keep_waiting = cast(list[str], d.pop("keep_waiting", UNSET))


        def _parse_undecided_verdict(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        undecided_verdict = _parse_undecided_verdict(d.pop("undecided_verdict", UNSET))


        customer_reply_settings = cls(
            conversation_id=conversation_id,
            support_agent_id=support_agent_id,
            case_data=case_data,
            wait_days=wait_days,
            round_limit=round_limit,
            keep_waiting=keep_waiting,
            undecided_verdict=undecided_verdict,
        )

        return customer_reply_settings

