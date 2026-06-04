"save/load field defs"
import json
from pathlib import Path


def save_field_defs(field_defs_file: str, field_defs: dict[Path, dict]):
    "save field definitions"
    field_def_filenames_as_str = {str(k): v for (k, v) in field_defs.items()}
    with open(field_defs_file, "w") as f:
        json.dump(field_def_filenames_as_str, f, indent=4)


def load_field_defs(field_defs_file, fail_silently=False):
    "load field definitions"
    try:
        with open(field_defs_file) as f:
            return json.load(f)
    except OSError:
        if fail_silently:
            return {}
        raise
