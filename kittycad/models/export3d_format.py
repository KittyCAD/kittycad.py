from typing import Union

from pydantic import RootModel

from .kcl_export_format import KclExportFormat
from .output_format3d import OutputFormat3d

Export3dFormat = RootModel[
    Union[
        OutputFormat3d,
        KclExportFormat,
    ]
]
