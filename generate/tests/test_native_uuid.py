"""Native UUID validation and serialization across the SDK's wire formats."""

import json
from datetime import datetime, timezone
from typing import Any, cast
from uuid import UUID

import bson
import pytest
from pydantic import BaseModel, ValidationError

from kittycad import WebSocketModelingCommandsWs
from kittycad.models import (
    CreateProjectRequest,
    CreateProjectVersionRequest,
    ModelingCmd,
    ModelingCmdId,
    Uuid,
    WebSocketRequest,
)
from kittycad.models.modeling_cmd import OptionDefaultCameraFocusOn
from kittycad.models.web_socket_request import OptionModelingCmdReq
from kittycad.types import serialize_bson_body, serialize_request_body

VALUE = "00000000-0000-4000-8000-000000000001"


def test_uuid_compatibility_names_are_native_aliases():
    assert Uuid is UUID
    assert ModelingCmdId is UUID


@pytest.mark.parametrize("value", [VALUE, UUID(VALUE)])
def test_uuid_fields_accept_strings_and_uuid_objects(value):
    body = CreateProjectRequest.model_validate(
        {"title": "Bracket", "library_id": value}
    )
    assert type(body.library_id) is UUID
    assert body.library_id == UUID(VALUE)
    assert body.model_dump()["library_id"] == UUID(VALUE)
    assert body.to_dict()["library_id"] == UUID(VALUE)
    assert body.model_dump(mode="json")["library_id"] == VALUE
    assert json.loads(body.to_json())["library_id"] == VALUE
    assert json.loads(serialize_request_body(body))["library_id"] == VALUE
    assert (
        body.model_json_schema()["properties"]["library_id"]["anyOf"][0]["format"]
        == "uuid"
    )


@pytest.mark.parametrize("value", ["", "not-a-uuid", "123", 42])
def test_inline_and_referenced_uuid_fields_reject_invalid_values(value):
    with pytest.raises(ValidationError):
        CreateProjectRequest.model_validate({"title": "Bracket", "library_id": value})
    with pytest.raises(ValidationError):
        CreateProjectVersionRequest.model_validate(
            {"title": "Bracket", "parent_version_id": value}
        )


def test_uuid_json_serialization_handles_nested_containers_and_keys():
    identifier = UUID(VALUE)
    payload = {
        "id": identifier,
        "ids": [identifier],
        "mapping": {identifier: identifier},
    }
    assert json.loads(serialize_request_body(payload)) == {
        "id": VALUE,
        "ids": [VALUE],
        "mapping": {VALUE: VALUE},
    }
    body = CreateProjectRequest.model_validate({"title": "Bracket", "library_id": None})
    assert json.loads(serialize_request_body(body))["library_id"] is None


def test_bson_uuid_serialization_preserves_binary_data_dates_and_explicit_null():
    class Payload(BaseModel):
        id: UUID
        binary: bytes
        date: datetime
        note: str | None = None

    now = datetime(2026, 11, 30, tzinfo=timezone.utc)
    body = Payload(id=UUID(VALUE), binary=b"\x00\xff", date=now, note=None)
    decoded = bson.decode(bson.encode(serialize_bson_body(body)))
    assert decoded["id"] == VALUE
    assert decoded["binary"] == b"\x00\xff"
    assert decoded["date"] == now.replace(tzinfo=None)
    assert decoded["note"] is None


def test_modeling_websocket_sends_uuid_strings_in_json_and_bson():
    messages: list[Any] = []

    class Connection:
        def send(self, payload):
            messages.append(payload)

    websocket = WebSocketModelingCommandsWs.__new__(WebSocketModelingCommandsWs)
    websocket.ws = cast(Any, Connection())
    identifier = UUID(VALUE)
    request = WebSocketRequest(
        OptionModelingCmdReq(
            cmd=ModelingCmd(OptionDefaultCameraFocusOn(uuid=identifier)),
            cmd_id=identifier,
        )
    )
    websocket.send(request)
    websocket.send_binary(request)
    expected = request.model_dump(mode="json", by_alias=True, exclude_none=True)
    assert json.loads(messages[0]) == expected
    assert bson.decode(messages[1]) == expected
    assert expected["cmd_id"] == VALUE
    assert expected["cmd"]["uuid"] == VALUE
