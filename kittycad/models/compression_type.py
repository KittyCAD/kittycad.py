from enum import Enum


class CompressionType(str, Enum):
    """Compression requested by a command. Small or incompressible payloads may remain uncompressed."""  # noqa: E501

    """# Zstandard framing, detected by magic bytes `28 b5 2f fd`."""  # noqa: E501

    ZSTD = "zstd"

    def __str__(self) -> str:
        return str(self.value)
