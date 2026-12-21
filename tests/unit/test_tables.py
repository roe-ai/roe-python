"""Unit tests for the generated ``roe.api.tables.TablesAPI`` facade."""

from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import MagicMock

import httpx

from roe.api.tables import TablesAPI


ORG_ID = "323e4567-e89b-12d3-a456-426614174002"


def _api(
    organization_id: str | None, table_name: str, written_rows: int
) -> tuple[TablesAPI, MagicMock]:
    request = MagicMock(
        return_value=httpx.Response(
            201,
            json={
                "table_name": table_name,
                "organization_id": ORG_ID,
                "summary": {"written_rows": written_rows},
            },
        )
    )
    raw_client = MagicMock()
    raw_client.get_httpx_client.return_value = SimpleNamespace(request=request)
    config = SimpleNamespace(organization_id=organization_id)
    return TablesAPI(config, raw_client), request


def test_tables_upload_builds_multipart_request_from_bytes():
    api, request = _api(ORG_ID, "customers", 1)

    result = api.upload(
        table_name="customers",
        file=b"name\nAda\n",
        with_headers=True,
    )

    request.assert_called_once()
    kwargs = request.call_args.kwargs
    assert kwargs["method"] == "post"
    assert kwargs["url"] == "/v1/tables/upload/"
    parts = dict(kwargs["files"])
    assert parts["table_name"][1] == b"customers"
    assert parts["with_headers"][1] == b"True"
    assert parts["organization_id"][1] == ORG_ID
    assert parts["file"][0] == "upload.csv"
    assert parts["file"][2] == "text/csv"
    assert result.table_name == "customers"
    assert str(result.organization_id) == ORG_ID


def test_tables_upload_leaves_the_multipart_boundary_to_httpx():
    api, request = _api(ORG_ID, "customers", 1)

    api.upload(table_name="customers", file=b"name\nAda\n")

    assert "Content-Type" not in request.call_args.kwargs["headers"]


def test_tables_upload_omits_organization_id_when_not_configured():
    api, request = _api(None, "customers", 1)

    api.upload(
        table_name="customers",
        file=b"name\nAda\n",
    )

    assert "organization_id" not in dict(request.call_args.kwargs["files"])


def test_tables_upload_via_roe_client_generated_registry():
    from roe import RoeClient

    seen: dict[str, str] = {}

    def handler(request: httpx.Request) -> httpx.Response:
        seen["content_type"] = request.headers["content-type"]
        return httpx.Response(
            201,
            json={
                "table_name": "events",
                "organization_id": ORG_ID,
                "summary": {"written_rows": 2},
            },
        )

    client = RoeClient(
        api_key="test-key",
        organization_id=ORG_ID,
        base_url="https://example.invalid",
    )
    client.tables._raw.set_httpx_client(
        httpx.Client(
            base_url="https://example.invalid",
            transport=httpx.MockTransport(handler),
        )
    )
    try:
        result = client.tables.upload(
            table_name="events",
            file=b"id\n1\n2\n",
            with_headers=True,
        )
    finally:
        client.close()

    assert result.table_name == "events"
    assert seen["content_type"].startswith("multipart/form-data; boundary=")
    assert seen["content_type"] != "multipart/form-data; boundary=+++"
