"""Exercise UUID and inline enum types in generated models and methods."""

import json
from types import ModuleType
from typing import get_type_hints

import pytest
from pydantic import ValidationError

from generate.generate import generate_type_and_example_python
from generate.type_generators import generate_object_type_code
from generate.utils import process_endpoint_parameters
from kittycad.models import Uuid
from kittycad.types import serialize_request_body

VALUE = "00000000-0000-4000-8000-000000000001"
UUID_SCHEMA = {"type": "string", "format": "uuid"}
UUID_REF = {"$ref": "#/components/schemas/Uuid"}
DATA = {"components": {"schemas": {"Uuid": UUID_SCHEMA}}}


def test_inline_and_referenced_uuid_fields_round_trip():
    schema = {
        "type": "object",
        "properties": {
            "inline": UUID_SCHEMA,
            "reference": UUID_REF,
            "nullable": {**UUID_SCHEMA, "nullable": True},
            "ids": {"type": "array", "items": UUID_SCHEMA},
            "lookup": {"type": "object", "additionalProperties": UUID_SCHEMA},
        },
        "required": ["inline", "reference", "nullable", "ids", "lookup"],
    }
    source = generate_object_type_code(
        "UUIDPayload", schema, "object", DATA, None, None
    )
    module = ModuleType("kittycad.models.generated_uuid_payload")
    module.__package__ = "kittycad.models"
    exec(source, module.__dict__)
    model = module.UUIDPayload
    payload = {
        "inline": VALUE,
        "reference": VALUE,
        "nullable": None,
        "ids": [VALUE],
        "lookup": {"id": VALUE},
    }
    instance = model.model_validate(payload)
    assert isinstance(instance.inline, Uuid)
    assert isinstance(instance.reference, Uuid)
    assert instance.nullable is None
    assert isinstance(instance.ids[0], Uuid)
    assert isinstance(instance.lookup["id"], Uuid)
    assert json.loads(serialize_request_body(instance)) == payload
    assert get_type_hints(model)["inline"] is Uuid
    with pytest.raises(ValidationError):
        model.model_validate({k: v for k, v in payload.items() if k != "nullable"})


@pytest.mark.parametrize("schema", [UUID_SCHEMA, UUID_REF])
def test_uuid_parameter_example_constructs_the_declared_type(schema):
    type_name, example, imports = generate_type_and_example_python(
        "", schema, DATA, None, None
    )
    namespace: dict = {}
    exec(imports, namespace)
    value = eval(example, namespace)
    assert type_name == "Uuid"
    assert isinstance(value, Uuid)
    assert str(value) == VALUE


def test_inline_uuid_parameters_and_collections_keep_uuid_types():
    endpoint = {
        "parameters": [
            {"name": "id", "in": "path", "required": True, "schema": UUID_SCHEMA},
            {
                "name": "ids",
                "in": "query",
                "schema": {"type": "array", "items": UUID_SCHEMA},
            },
        ]
    }
    args = process_endpoint_parameters(endpoint, DATA)
    assert args[0]["type"] == "Uuid"
    assert args[1]["type"] == "Optional[List[Uuid]]"
