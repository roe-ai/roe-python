from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.post_action_spec_request import PostActionSpecRequest





T = TypeVar("T", bound="AgentVersionCreateRequest")



@_attrs_define
class AgentVersionCreateRequest:
    """ Serializer for creating new agent versions

        Attributes:
            version_name (str | Unset): Version name for the agent version. Defaults to 'unnamed version' if not provided.
            description (None | str | Unset): Description for the agent version.
            input_definitions (Any | Unset): List of input definitions for this agent version. Engines with fixed job inputs
                (the policy-aware investigation engines) accept only the keys they declare; any additional key is rejected. Per-
                case detail belongs inside the value of an accepted field, which is free text. Each may carry an entity_type
                (see AgentInputDefinition); left out, Roe marks it in the background on engines that support memory.
            engine_config (Any | Unset): Engine configuration as a dictionary of string key-value pairs.
            post_actions (list[PostActionSpecRequest] | Unset): Connector write actions for this version. Omitted: the new
                version keeps the current version's actions. A list: those become the new version's actions. []: the new version
                has none.
     """

    version_name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    input_definitions: Any | Unset = UNSET
    engine_config: Any | Unset = UNSET
    post_actions: list[PostActionSpecRequest] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.post_action_spec_request import PostActionSpecRequest # noqa: PLC0415
        version_name = self.version_name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        input_definitions = self.input_definitions

        engine_config = self.engine_config

        post_actions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.post_actions, Unset):
            post_actions = []
            for post_actions_item_data in self.post_actions:
                post_actions_item = post_actions_item_data.to_dict()
                post_actions.append(post_actions_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if version_name is not UNSET:
            field_dict["version_name"] = version_name
        if description is not UNSET:
            field_dict["description"] = description
        if input_definitions is not UNSET:
            field_dict["input_definitions"] = input_definitions
        if engine_config is not UNSET:
            field_dict["engine_config"] = engine_config
        if post_actions is not UNSET:
            field_dict["post_actions"] = post_actions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_action_spec_request import PostActionSpecRequest # noqa: PLC0415
        d = dict(src_dict)
        version_name = d.pop("version_name", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        input_definitions = d.pop("input_definitions", UNSET)

        engine_config = d.pop("engine_config", UNSET)

        _post_actions = d.pop("post_actions", UNSET)
        post_actions: list[PostActionSpecRequest] | Unset = UNSET
        if _post_actions is not UNSET:
            post_actions = []
            for post_actions_item_data in _post_actions:
                post_actions_item = PostActionSpecRequest.from_dict(post_actions_item_data)



                post_actions.append(post_actions_item)


        agent_version_create_request = cls(
            version_name=version_name,
            description=description,
            input_definitions=input_definitions,
            engine_config=engine_config,
            post_actions=post_actions,
        )


        agent_version_create_request.additional_properties = d
        return agent_version_create_request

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
