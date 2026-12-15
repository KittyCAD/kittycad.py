from enum import Enum


class AssemblySolveStatus(str, Enum):
    """The outcome reported by the engine after attempting to solve an assembly."""  # noqa: E501

    """# Every constraint error is within the allowed tolerance."""  # noqa: E501

    SATISFIED = "satisfied"

    """# The engine identified a set of constraints that cannot all be satisfied by any placement of the assembly's instances."""  # noqa: E501

    OVERCONSTRAINED = "overconstrained"

    """# The solver stopped after reaching its configured limit on attempts to adjust placements. At least one constraint remains unmet at the returned pose. A satisfying pose may still exist."""  # noqa: E501

    ATTEMPT_LIMIT = "attempt_limit"

    def __str__(self) -> str:
        return str(self.value)
