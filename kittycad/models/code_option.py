from enum import Enum


class CodeOption(str, Enum):
    """`CodeOption`"""  # noqa: E501

    PARSE = "parse"

    MOCK_EXECUTE = "mock_execute"

    EXECUTE = "execute"

    def __str__(self) -> str:
        return str(self.value)
