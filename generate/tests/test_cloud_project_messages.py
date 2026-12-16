"""Check cloud project messages against the generated SDK without a live API."""

import httpx
import pytest

from kittycad import AsyncKittyCAD, KittyCAD
from kittycad.models import MlCopilotClientMessage, MlCopilotServerMessage

PROJECT = "00000000-0000-4000-8000-000000000001"


def test_copilot_cloud_save_messages():
    prompt = {
        "type": "user",
        "content": "Change the radius",
        "cloud_project": {"project_id": f"cloud:{PROJECT}", "expected_revision": "v1"},
    }
    request = MlCopilotClientMessage.model_validate(prompt)
    assert request.model_dump(exclude_none=True) == prompt
    for message in (
        {"conversation_id": {"conversation_id": "session"}},
        {"conversation_id": {"conversation_id": "session", "cloud_project_save": True}},
        {
            "tool_output": {
                "result": {
                    "type": "cloud_project_saved",
                    "project_id": f"cloud:{PROJECT}",
                    "call_id": "save-1",
                    "ok": True,
                    "output": {"id": PROJECT, "revision": "v2"},
                }
            }
        },
    ):
        response = MlCopilotServerMessage.model_validate(message)
        assert response.model_dump(exclude_none=True) == message


def event_stream(request: httpx.Request) -> httpx.Response:
    assert request.url.path == "/user/events"
    assert request.headers["Authorization"] == "Bearer caller"
    return httpx.Response(
        200,
        headers={"Content-Type": "text/event-stream"},
        stream=httpx.ByteStream(b"event: ready\ndata: {}\n\n"),
    )


def test_user_events_stream():
    with KittyCAD(
        token="caller",
        http_client=httpx.Client(transport=httpx.MockTransport(event_stream)),
    ) as client:
        with client.events.user_events() as response:
            assert not response.is_stream_consumed
            assert next(response.iter_lines()) == "event: ready"
        assert response.is_closed


@pytest.mark.asyncio
async def test_async_user_events_stream():
    async with AsyncKittyCAD(
        token="caller",
        http_client=httpx.AsyncClient(transport=httpx.MockTransport(event_stream)),
    ) as client:
        async with client.events.user_events() as response:
            assert not response.is_stream_consumed
            assert await anext(response.aiter_lines()) == "event: ready"
        assert response.is_closed
