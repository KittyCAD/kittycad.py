import datetime
from typing import List, Literal, Optional, Union

from pydantic import Field, RootModel
from typing_extensions import Annotated

from ..models.project_file_change import ProjectFileChange
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class OptionProjectChanged(KittyCadBaseModel):
    """A current project snapshot was saved, including initial creation."""

    changes: Optional[List[ProjectFileChange]] = None

    created_at: datetime.datetime

    id: Uuid

    parent_revision: Optional[Uuid] = None

    project_id: Uuid

    revision: Uuid

    type: Literal["project_changed"] = "project_changed"


class OptionProjectMetadataChanged(KittyCadBaseModel):
    """Project metadata changed without a content save."""

    created_at: datetime.datetime

    id: Uuid

    project_id: Uuid

    type: Literal["project_metadata_changed"] = "project_metadata_changed"


class OptionProjectAccessChanged(KittyCadBaseModel):
    """Project ownership changed. Refetch it to check current access."""

    created_at: datetime.datetime

    id: Uuid

    project_id: Uuid

    type: Literal["project_access_changed"] = "project_access_changed"


class OptionProjectDeleted(KittyCadBaseModel):
    """A project was deleted."""

    created_at: datetime.datetime

    id: Uuid

    project_id: Uuid

    type: Literal["project_deleted"] = "project_deleted"


ApiEvent = RootModel[
    Annotated[
        Union[
            OptionProjectChanged,
            OptionProjectMetadataChanged,
            OptionProjectAccessChanged,
            OptionProjectDeleted,
        ],
        Field(discriminator="type"),
    ]
]
