from ..models.feature_report import FeatureReport
from .base import KittyCadBaseModel


class FeatureReportCommandResponse(KittyCadBaseModel):
    """The response from the `FeatureReport` command."""

    report_json: FeatureReport
