from typing import Optional

from .base import KittyCadBaseModel


class AnnouncementVideo(KittyCadBaseModel):
    """A video, a standalone image, or a video with a cover image."""

    cover_url: Optional[str] = None

    url: Optional[str] = None
