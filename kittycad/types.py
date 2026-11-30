"""Contains some shared types for properties"""

import json
from typing import (
    Any,
    BinaryIO,
    Generic,
    MutableMapping,
    Optional,
    TextIO,
    Tuple,
    TypeVar,
    Union,
)
from uuid import UUID

import attr
from pydantic import BaseModel, RootModel


class Unset:
    def __bool__(self) -> bool:
        return False


UNSET: Unset = Unset()

FileJsonType = Tuple[Optional[str], Union[BinaryIO, TextIO], Optional[str]]


@attr.s(auto_attribs=True)
class File:
    """Contains information for file uploads"""

    payload: Union[BinaryIO, TextIO]
    file_name: Optional[str] = None
    mime_type: Optional[str] = None

    def to_tuple(self) -> FileJsonType:
        """Return a tuple representation that httpx will accept for multipart/form-data"""  # noqa: E501
        return self.file_name, self.payload, self.mime_type


T = TypeVar("T")


@attr.s(auto_attribs=True)
class Response(Generic[T]):
    """A response from an endpoint"""  # noqa: E501

    status_code: int
    content: bytes
    headers: MutableMapping[str, str]
    parsed: T


def serialize_request_body(body: Any) -> str:
    """Serialize a request body without dropping explicit API semantics."""
    if isinstance(body, BaseModel):
        payload = body.model_dump(mode="json", by_alias=True, exclude_none=True)
        payload = _restore_explicit_nulls(body, payload)
        return json.dumps(payload, separators=(",", ":"))

    return json.dumps(_stringify_uuids(body), separators=(",", ":"))


def serialize_bson_body(body: Any) -> Any:
    """Keep BSON bytes and dates while encoding UUIDs as API strings."""
    if isinstance(body, BaseModel):
        body = _restore_explicit_nulls(
            body, body.model_dump(by_alias=True, exclude_none=True)
        )
    return _stringify_uuids(body)


def _stringify_uuids(value: Any) -> Any:
    if isinstance(value, UUID):
        return str(value)
    if isinstance(value, dict):
        return {
            _stringify_uuids(key): _stringify_uuids(item) for key, item in value.items()
        }
    if isinstance(value, (list, tuple)):
        return [_stringify_uuids(item) for item in value]
    return value


def _restore_explicit_nulls(value: Any, payload: Any) -> Any:
    if isinstance(value, RootModel):
        return _restore_explicit_nulls(value.root, payload)

    if isinstance(value, BaseModel) and isinstance(payload, dict):
        for field_name, field in type(value).model_fields.items():
            key = _serialized_field_name(field_name, field)
            field_value = getattr(value, field_name)

            if field_name in value.model_fields_set and field_value is None:
                payload[key] = None
            elif key in payload:
                payload[key] = _restore_explicit_nulls(field_value, payload[key])

        return payload

    if isinstance(value, (list, tuple)) and isinstance(payload, list):
        for index, item in enumerate(value):
            if index < len(payload):
                payload[index] = _restore_explicit_nulls(item, payload[index])
        return payload

    if isinstance(value, dict) and isinstance(payload, dict):
        for key, item in value.items():
            if key in payload:
                payload[key] = _restore_explicit_nulls(item, payload[key])
        return payload

    return payload


def _serialized_field_name(field_name: str, field: Any) -> str:
    key = field.serialization_alias or field.alias or field_name
    if isinstance(key, str):
        return key
    return field_name


__all__ = [
    "File",
    "Response",
    "FileJsonType",
    "serialize_request_body",
    "serialize_bson_body",
]
