from ..models.oauth2_grant_type import OAuth2GrantType
from ..models.uuid import Uuid
from .base import KittyCadBaseModel


class DeviceAccessTokenRequestForm(KittyCadBaseModel):
    """The form for a device access token request."""

    client_id: Uuid

    device_code: Uuid

    grant_type: OAuth2GrantType
