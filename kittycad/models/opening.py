from enum import Enum


class Opening(str, Enum):
    """The geometry recognized at one open end, looking inward along the hole profile. Classification examines up to three adjacent wall sections and treats radii within 0.001 mm as equal."""  # noqa: E501

    """# A cylindrical mouth that continues alone or leads into a wider section."""  # noqa: E501

    STRAIGHT = "straight"

    """# A taper narrowing into a cylindrical bore."""  # noqa: E501

    COUNTER_SINK = "counter_sink"

    """# A cylindrical recess stepping down to a smaller cylindrical bore."""  # noqa: E501

    COUNTER_BORE = "counter_bore"

    """# A cylindrical recess tapering into a smaller cylindrical bore."""  # noqa: E501

    COUNTER_DRILL = "counter_drill"

    """# The local wall sections do not match a built-in opening shape."""  # noqa: E501

    UNCLASSIFIED = "unclassified"

    def __str__(self) -> str:
        return str(self.value)
