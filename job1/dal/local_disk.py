import json
import shutil
from pathlib import Path
from typing import List, Dict, Any

def prepare_directory(path: str) -> None:
    """
    Prepare directory for idempotent data writing.
    Deletes the directory if it exists and recreates it.
    """
    dir_path = Path(path)
    if dir_path.exists():
        shutil.rmtree(dir_path)
    dir_path.mkdir(parents=True, exist_ok=True)

def save_to_disk(json_content: List[Dict[str, Any]], path: str) -> None:
    """
    Save JSON-serializable list of dicts to a file.
    """
    file_path = Path(path)

    if not isinstance(json_content, list):
        raise ValueError("json_content must be a list of dictionaries")

    # Create directories if missing
    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", encoding="utf-8") as f:
        json.dump(json_content, f, indent=2, ensure_ascii=False)
