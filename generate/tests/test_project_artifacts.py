"""Exercise the generated version-scoped artifact methods through HTTPX."""

from hashlib import sha256
from uuid import UUID

import httpx
import pytest

from kittycad import AsyncKittyCAD, KittyCAD
from kittycad.exceptions import KittyCADClientError
from kittycad.models import ArtifactUploadSpec, CreateArtifactsRequest, ProjectArtifact

PROJECT = UUID(int=1)
VERSION = UUID(int=2)
ARTIFACT = UUID(int=3)
ROOT = f"/user/projects/{PROJECT}/versions/{VERSION}/artifacts"
DATA = b"\x00\xff\x80"
SPEC = ArtifactUploadSpec(name="mesh.stl", kind="mesh", content_type="model/stl")
REQUEST = CreateArtifactsRequest(artifacts=[SPEC])
RESULT = {
    **SPEC.model_dump(mode="json"),
    "id": str(ARTIFACT),
    "project_id": str(PROJECT),
    "version_id": str(VERSION),
    "byte_size": len(DATA),
    "sha256": sha256(DATA).hexdigest(),
    "producer": "user_upload",
    "created_at": "2026-12-15T00:00:00Z",
}


def handle(request: httpx.Request) -> httpx.Response:
    assert request.headers["Authorization"] == "Bearer caller"
    path = request.url.path
    if request.method == "POST":
        assert path == ROOT
        assert request.headers["Content-Type"].startswith("multipart/form-data;")
        assert b'name="body"' in request.content
        assert b'filename="mesh.stl"' in request.content
        assert DATA in request.content
        return httpx.Response(201, json=[RESULT])
    assert request.method == "GET"
    if path == ROOT:
        assert request.url.params["limit"] == "1"
        if "page_token" in request.url.params:
            assert request.url.params["page_token"] == "page+/="
            return httpx.Response(200, json={"items": []})
        return httpx.Response(200, json={"items": [RESULT], "next_page": "page+/="})
    if path == f"{ROOT}/{ARTIFACT}":
        return httpx.Response(200, json=RESULT)
    if path == f"{ROOT}/{ARTIFACT}/contents":
        return httpx.Response(200, stream=httpx.ByteStream(DATA))
    return httpx.Response(404, json={"message": "Unknown artifact"})


def test_project_artifacts():
    with KittyCAD(
        token="caller", http_client=httpx.Client(transport=httpx.MockTransport(handle))
    ) as client:
        api = client.projects
        created = api.create_project_artifacts(
            PROJECT, VERSION, REQUEST, {SPEC.name: DATA}
        )
        assert [item.id for item in created] == [ARTIFACT]
        assert list(api.list_project_artifacts(PROJECT, VERSION, limit=1)) == created
        assert api.get_project_artifact(PROJECT, VERSION, ARTIFACT) == created[0]
        with api.download_project_artifact(PROJECT, VERSION, ARTIFACT) as response:
            assert not response.is_stream_consumed
            assert response.read() == DATA
        assert response.is_closed
        with pytest.raises(KittyCADClientError, match="Unknown artifact"):
            with api.download_project_artifact(PROJECT, VERSION, UUID(int=4)):
                pytest.fail("A failed download should raise before yielding the body")


@pytest.mark.asyncio
async def test_async_project_artifacts():
    async with AsyncKittyCAD(
        token="caller",
        http_client=httpx.AsyncClient(transport=httpx.MockTransport(handle)),
    ) as client:
        api = client.projects
        created = await api.create_project_artifacts(
            PROJECT, VERSION, REQUEST, {SPEC.name: DATA}
        )
        assert [item.id for item in created] == [ARTIFACT]
        item: ProjectArtifact
        listed: list[ProjectArtifact] = []
        async for item in api.list_project_artifacts(PROJECT, VERSION, limit=1):
            listed.append(item)
        assert listed == created
        assert await api.get_project_artifact(PROJECT, VERSION, ARTIFACT) == created[0]
        async with api.download_project_artifact(
            PROJECT, VERSION, ARTIFACT
        ) as response:
            assert not response.is_stream_consumed
            assert await response.aread() == DATA
        assert response.is_closed
        with pytest.raises(KittyCADClientError, match="Unknown artifact"):
            async with api.download_project_artifact(PROJECT, VERSION, UUID(int=4)):
                pytest.fail("A failed download should raise before yielding the body")
