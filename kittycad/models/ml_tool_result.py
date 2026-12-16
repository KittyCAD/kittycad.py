from typing import Dict, Literal, Optional, Union

from pydantic import Field, RootModel
from typing_extensions import Annotated

from ..models.ml_copilot_cloud_save_receipt import MlCopilotCloudSaveReceipt
from ..models.zookeeper_edit_patch import ZookeeperEditPatch
from .base import KittyCadBaseModel


class OptionTextToCad(KittyCadBaseModel):
    """Response from the `TextToCad` tool."""

    error: Optional[str] = None

    outputs: Optional[Dict[str, str]] = None

    project_name: Optional[str] = None

    status_code: int

    type: Literal["text_to_cad"] = "text_to_cad"


class OptionEditKclCode(KittyCadBaseModel):
    """Response from the `EditKclCode` tool."""

    error: Optional[str] = None

    outputs: Optional[Dict[str, str]] = None

    project_name: Optional[str] = None

    status_code: int

    type: Literal["edit_kcl_code"] = "edit_kcl_code"

    zookeeper_edit_patch: Optional[ZookeeperEditPatch] = None


class OptionCloudProjectSaved(KittyCadBaseModel):
    """One completed, revision-conditional cloud project save."""

    call_id: str

    ok: bool

    output: MlCopilotCloudSaveReceipt

    project_id: str

    type: Literal["cloud_project_saved"] = "cloud_project_saved"


class OptionMechanicalKnowledgeBase(KittyCadBaseModel):
    """Mechanical knowledge base response."""

    response: str

    type: Literal["mechanical_knowledge_base"] = "mechanical_knowledge_base"


MlToolResult = RootModel[
    Annotated[
        Union[
            OptionTextToCad,
            OptionEditKclCode,
            OptionCloudProjectSaved,
            OptionMechanicalKnowledgeBase,
        ],
        Field(discriminator="type"),
    ]
]
