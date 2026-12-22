from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.auth_methods_enum import AuthMethodsEnum
from typing import cast

if TYPE_CHECKING:
  from ..models.connector_browser_session import ConnectorBrowserSession
  from ..models.connector_metadata_dynamic_input_fields import ConnectorMetadataDynamicInputFields





T = TypeVar("T", bound="ConnectorMetadata")



@_attrs_define
class ConnectorMetadata:
    """ Serializer for connector metadata.

        Attributes:
            id (str):
            display_name (str):
            description (str):
            icon (str):
            category (str):
            config_schema (Any):
            auth_schema (Any):
            supports_delivery (bool):
            delivery_config_schema (Any | None):
            dynamic_input_fields (ConnectorMetadataDynamicInputFields):
            dynamic_input_test_fields (list[str]):
            browser_session (ConnectorBrowserSession | None):
            sign_in_config_fields (list[str]): Config fields a connection must fill in before it can save a browser sign-in
                of a whole site; empty when the connector has none.
            auth_methods (list[AuthMethodsEnum]): How people give this connector credentials, default first.
            test_proves_credentials (bool): Whether a passing connection test proves the credentials work, rather than only
                that the service answered.
            requires_setup (bool): Whether this connector's context sources must use a setup.
     """

    id: str
    display_name: str
    description: str
    icon: str
    category: str
    config_schema: Any
    auth_schema: Any
    supports_delivery: bool
    delivery_config_schema: Any | None
    dynamic_input_fields: ConnectorMetadataDynamicInputFields
    dynamic_input_test_fields: list[str]
    browser_session: ConnectorBrowserSession | None
    sign_in_config_fields: list[str]
    auth_methods: list[AuthMethodsEnum]
    test_proves_credentials: bool
    requires_setup: bool
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.connector_browser_session import ConnectorBrowserSession # noqa: PLC0415
        from ..models.connector_metadata_dynamic_input_fields import ConnectorMetadataDynamicInputFields # noqa: PLC0415
        id = self.id

        display_name = self.display_name

        description = self.description

        icon = self.icon

        category = self.category

        config_schema = self.config_schema

        auth_schema = self.auth_schema

        supports_delivery = self.supports_delivery

        delivery_config_schema: Any | None
        delivery_config_schema = self.delivery_config_schema

        dynamic_input_fields = self.dynamic_input_fields.to_dict()

        dynamic_input_test_fields = self.dynamic_input_test_fields



        browser_session: dict[str, Any] | None
        if isinstance(self.browser_session, ConnectorBrowserSession):
            browser_session = self.browser_session.to_dict()
        else:
            browser_session = self.browser_session

        sign_in_config_fields = self.sign_in_config_fields



        auth_methods = []
        for auth_methods_item_data in self.auth_methods:
            auth_methods_item = auth_methods_item_data.value
            auth_methods.append(auth_methods_item)



        test_proves_credentials = self.test_proves_credentials

        requires_setup = self.requires_setup


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "id": id,
            "display_name": display_name,
            "description": description,
            "icon": icon,
            "category": category,
            "config_schema": config_schema,
            "auth_schema": auth_schema,
            "supports_delivery": supports_delivery,
            "delivery_config_schema": delivery_config_schema,
            "dynamic_input_fields": dynamic_input_fields,
            "dynamic_input_test_fields": dynamic_input_test_fields,
            "browser_session": browser_session,
            "sign_in_config_fields": sign_in_config_fields,
            "auth_methods": auth_methods,
            "test_proves_credentials": test_proves_credentials,
            "requires_setup": requires_setup,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.connector_browser_session import ConnectorBrowserSession # noqa: PLC0415
        from ..models.connector_metadata_dynamic_input_fields import ConnectorMetadataDynamicInputFields # noqa: PLC0415
        d = dict(src_dict)
        id = d.pop("id")

        display_name = d.pop("display_name")

        description = d.pop("description")

        icon = d.pop("icon")

        category = d.pop("category")

        config_schema = d.pop("config_schema")

        auth_schema = d.pop("auth_schema")

        supports_delivery = d.pop("supports_delivery")

        def _parse_delivery_config_schema(data: object) -> Any | None:
            if data is None:
                return data
            return cast(Any | None, data)

        delivery_config_schema = _parse_delivery_config_schema(d.pop("delivery_config_schema"))


        dynamic_input_fields = ConnectorMetadataDynamicInputFields.from_dict(d.pop("dynamic_input_fields"))




        dynamic_input_test_fields = cast(list[str], d.pop("dynamic_input_test_fields"))


        def _parse_browser_session(data: object) -> ConnectorBrowserSession | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                browser_session_type_0 = ConnectorBrowserSession.from_dict(data)



                return browser_session_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(ConnectorBrowserSession | None, data)

        browser_session = _parse_browser_session(d.pop("browser_session"))


        sign_in_config_fields = cast(list[str], d.pop("sign_in_config_fields"))


        auth_methods = []
        _auth_methods = d.pop("auth_methods")
        for auth_methods_item_data in (_auth_methods):
            auth_methods_item = AuthMethodsEnum(auth_methods_item_data)



            auth_methods.append(auth_methods_item)


        test_proves_credentials = d.pop("test_proves_credentials")

        requires_setup = d.pop("requires_setup")

        connector_metadata = cls(
            id=id,
            display_name=display_name,
            description=description,
            icon=icon,
            category=category,
            config_schema=config_schema,
            auth_schema=auth_schema,
            supports_delivery=supports_delivery,
            delivery_config_schema=delivery_config_schema,
            dynamic_input_fields=dynamic_input_fields,
            dynamic_input_test_fields=dynamic_input_test_fields,
            browser_session=browser_session,
            sign_in_config_fields=sign_in_config_fields,
            auth_methods=auth_methods,
            test_proves_credentials=test_proves_credentials,
            requires_setup=requires_setup,
        )


        connector_metadata.additional_properties = d
        return connector_metadata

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
