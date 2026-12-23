from enum import Enum


class SimulationPermission(str, Enum):
    """Account-wide authorization for new Zookeeper simulations."""  # noqa: E501

    """# Ask before each run."""  # noqa: E501

    ASK = "ask"

    """# Allow new simulations without prompting."""  # noqa: E501

    ALWAYS_ALLOW = "always_allow"

    """# Block new simulations."""  # noqa: E501

    NEVER = "never"

    def __str__(self) -> str:
        return str(self.value)
