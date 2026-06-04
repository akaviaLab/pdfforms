"""inspect pdf forms."""

from collections.abc import Iterable
from pathlib import Path

from . import pdftk


def inspect(pdf_files: Iterable[Path], field_defs: dict) -> dict:
    """Inspect pdf forms, extract field data and fill with field numbers."""
    for filename in pdf_files:
        field_defs[filename] = pdftk.inspect_pdf_fields(filename)
    return field_defs
