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

if TYPE_CHECKING:
  from ..models.agent_input_definition import AgentInputDefinition
  from ..models.base_agent import BaseAgent
  from ..models.post_action_spec import PostActionSpec
  from ..models.user_info import UserInfo





T = TypeVar("T", bound="AgentVersion")



@_attrs_define
class AgentVersion:
    """ Serializer for Agent (version) model

        Attributes:
            id (UUID):
            name (str):
            version_name (str): Version name for the agent version. Defaults to 'unnamed version' if not provided.
            created_at (datetime.datetime):
            engine_class_id (str): Get engine_class_id from base_agent.
            engine_name (str): Engine Display Name
            supports_memory (bool): True when this engine has a built-in memory profile, so memory profiles can be
                configured on it. Independent of whether memory is currently switched on.
            supports_lessons (bool): True when this engine learns lessons from feedback; other engines keep memories.
            input_definitions (list[AgentInputDefinition]): List of input definitions for this agent version. Engines with
                fixed job inputs (the policy-aware investigation engines) accept only the keys they declare; any additional key
                is rejected. Per-case detail belongs inside the value of an accepted field, which is free text.
            engine_config (Any): Engine configuration.
            post_actions (list[PostActionSpec]): Connector write actions configured on this version.
            tool_count (int | None): Agent tools this version's connector sources give it: the APIs each selects, or all its
                connection offers when it selects none. Every tool is sent to the model on each turn, and models choose worse
                past about 40. Null in lists, and when a Custom MCP source selects no tools, as only its server knows how many
                it lists.
            organization_id (UUID): Organization ID from base_agent.
            readonly (bool):
            base_agent (BaseAgent): Serializer for BaseAgent (agent config)
            creator (None | Unset | UserInfo):
            description (str | Unset): Description of the agent version.
     """

    id: UUID
    name: str
    version_name: str
    created_at: datetime.datetime
    engine_class_id: str
    engine_name: str
    supports_memory: bool
    supports_lessons: bool
    input_definitions: list[AgentInputDefinition]
    engine_config: Any
    post_actions: list[PostActionSpec]
    tool_count: int | None
    organization_id: UUID
    readonly: bool
    base_agent: BaseAgent
    creator: None | Unset | UserInfo = UNSET
    description: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.agent_input_definition import AgentInputDefinition # noqa: PLC0415
        from ..models.base_agent import BaseAgent # noqa: PLC0415
        from ..models.post_action_spec import PostActionSpec # noqa: PLC0415
        from ..models.user_info import UserInfo # noqa: PLC0415
        id = str(self.id)

        name = self.name

        version_name = self.version_name

        created_at = self.created_at.isoformat()

        engine_class_id = self.engine_class_id

        engine_name = self.engine_name

        supports_memory = self.supports_memory

        supports_lessons = self.supports_lessons

        input_definitions = []
        for input_definitions_item_data in self.input_definitions:
            input_definitions_item = input_definitions_item_data.to_dict()
            input_definitions.append(input_definitions_item)



        engine_config = self.engine_config

        post_actions = []
        for post_actions_item_data in self.post_actions:
            post_actions_item = post_actions_item_data.to_dict()
            post_actions.append(post_actions_item)



        tool_count: int | None
        tool_count = self.tool_count

        organization_id = str(self.organization_id)

        readonly = self.readonly

        base_agent = self.base_agent.to_dict()

        creator: dict[str, Any] | None | Unset
        if isinstance(self.creator, Unset):
            creator = UNSET
        elif isinstance(self.creator, UserInfo):
            creator = self.creator.to_dict()
        else:
            creator = self.creator

        description = self.description


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "name": name,
            "version_name": version_name,
            "created_at": created_at,
            "engine_class_id": engine_class_id,
            "engine_name": engine_name,
            "supports_memory": supports_memory,
            "supports_lessons": supports_lessons,
            "input_definitions": input_definitions,
            "engine_config": engine_config,
            "post_actions": post_actions,
            "tool_count": tool_count,
            "organization_id": organization_id,
            "readonly": readonly,
            "base_agent": base_agent,
        })
        if creator is not UNSET:
            field_dict["creator"] = creator
        if description is not UNSET:
            field_dict["description"] = description

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.agent_input_definition import AgentInputDefinition # noqa: PLC0415
        from ..models.base_agent import BaseAgent # noqa: PLC0415
        from ..models.post_action_spec import PostActionSpec # noqa: PLC0415
        from ..models.user_info import UserInfo # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        name = d.pop("name")

        version_name = d.pop("version_name")

        created_at = datetime.datetime.fromisoformat(d.pop("created_at"))




        engine_class_id = d.pop("engine_class_id")

        engine_name = d.pop("engine_name")

        supports_memory = d.pop("supports_memory")

        supports_lessons = d.pop("supports_lessons")

        input_definitions = []
        _input_definitions = d.pop("input_definitions")
        for input_definitions_item_data in (_input_definitions):
            input_definitions_item = AgentInputDefinition.from_dict(input_definitions_item_data)



            input_definitions.append(input_definitions_item)


        engine_config = d.pop("engine_config")

        post_actions = []
        _post_actions = d.pop("post_actions")
        for post_actions_item_data in (_post_actions):
            post_actions_item = PostActionSpec.from_dict(post_actions_item_data)



            post_actions.append(post_actions_item)


        def _parse_tool_count(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        tool_count = _parse_tool_count(d.pop("tool_count"))


        organization_id = UUID(d.pop("organization_id"))




        readonly = d.pop("readonly")

        base_agent = BaseAgent.from_dict(d.pop("base_agent"))




        def _parse_creator(data: object) -> None | Unset | UserInfo:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                creator_type_0 = UserInfo.from_dict(data)



                return creator_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UserInfo, data)

        creator = _parse_creator(d.pop("creator", UNSET))


        description = d.pop("description", UNSET)

        agent_version = cls(
            id=id,
            name=name,
            version_name=version_name,
            created_at=created_at,
            engine_class_id=engine_class_id,
            engine_name=engine_name,
            supports_memory=supports_memory,
            supports_lessons=supports_lessons,
            input_definitions=input_definitions,
            engine_config=engine_config,
            post_actions=post_actions,
            tool_count=tool_count,
            organization_id=organization_id,
            readonly=readonly,
            base_agent=base_agent,
            creator=creator,
            description=description,
        )


        agent_version.additional_properties = d
        return agent_version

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
