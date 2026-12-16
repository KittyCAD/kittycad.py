"""WebSocket response serialization must work without a live API connection."""

import json
from uuid import UUID

import pytest

from kittycad.models import MlCopilotServerMessage, WebSocketResponse

COMMAND_ID = UUID("16a06065-6ca3-4a96-a042-d0bec6b161a6")
OBJECT_ID = UUID("f61ac02e-77bd-468f-858f-fd4141a26acd")
API_CALL_ID = "91f7fd17-8846-4593-97ff-6400a81b8cdd"


@pytest.mark.parametrize("response_type", ["import_files", "default_camera_focus_on"])
def test_modeling_response_uuid_and_json_round_trip(response_type):
    data = {"object_id": str(OBJECT_ID)} if response_type == "import_files" else {}
    payload = {
        "success": True,
        "request_id": str(COMMAND_ID),
        "resp": {
            "type": "modeling",
            "data": {"modeling_response": {"type": response_type, "data": data}},
        },
    }
    message = WebSocketResponse.model_validate_json(json.dumps(payload))
    native = message.model_dump()
    assert native["success"] is True
    assert type(native["request_id"]) is UUID
    assert native["request_id"] == COMMAND_ID
    assert native["resp"]["data"]["modeling_response"]["type"] == response_type
    if response_type == "import_files":
        object_id = native["resp"]["data"]["modeling_response"]["data"]["object_id"]
        assert type(object_id) is UUID
        assert object_id == OBJECT_ID
    assert message.model_dump(mode="json") == payload
    assert json.loads(message.model_dump_json()) == payload


def test_deserialize_null_request_id():
    payload = {
        "success": True,
        "request_id": None,
        "resp": {
            "type": "modeling_session_data",
            "data": {"session": {"api_call_id": API_CALL_ID}},
        },
    }
    message = WebSocketResponse.model_validate_json(json.dumps(payload))
    native = message.model_dump()
    assert native["success"] is True
    assert native["request_id"] is None
    assert native["resp"]["type"] == "modeling_session_data"
    assert native["resp"]["data"]["session"]["api_call_id"] == API_CALL_ID


def test_wrapped_copilot_message_round_trip():
    payload = {"delta": {"delta": "hello"}}
    message = MlCopilotServerMessage.model_validate(payload)
    assert message.model_dump(exclude_none=True) == payload
    assert json.loads(message.model_dump_json()) == payload
