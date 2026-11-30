"""Inline string enums must retain their allowed values in generated models."""

import json
from types import ModuleType

import pytest
from pydantic import ValidationError

from generate.generate import generate_type_and_example_python
from generate.type_generators import generate_object_type_code
from kittycad.models import CreateProjectRequest, UpdateProjectRequest
from kittycad.types import serialize_request_body


@pytest.mark.parametrize("model", [CreateProjectRequest, UpdateProjectRequest])
@pytest.mark.parametrize("status", ["private", "draft", None])
def test_project_publication_status_accepts_only_request_states(model, status):
    body = model.model_validate({"title": "Bracket", "publication_status": status})
    assert body.publication_status == status
    assert json.loads(serialize_request_body(body))["publication_status"] == status
    for invalid in ["published", "pending_review", "anything"]:
        with pytest.raises(ValidationError):
            model.model_validate({"title": "Bracket", "publication_status": invalid})


def test_inline_enum_examples_and_validation():
    enum_schema = {
        "type": "string",
        "enum": ["private", "draft", None],
        "nullable": True,
    }
    schema = {
        "type": "object",
        "properties": {"status": enum_schema},
        "required": ["status"],
    }
    source = generate_object_type_code(
        "StatusPayload", schema, "object", {}, None, None
    )
    module = ModuleType("kittycad.models.generated_status_payload")
    module.__package__ = "kittycad.models"
    exec(source, module.__dict__)
    _, example, imports = generate_type_and_example_python(
        "", enum_schema, {}, None, None
    )
    namespace: dict = {}
    exec(imports, namespace)
    assert module.StatusPayload(status=eval(example, namespace)).status == "private"
    assert module.StatusPayload(status=None).status is None
    with pytest.raises(ValidationError):
        module.StatusPayload(status="published")
