from pathlib import Path
from fastavro import writer, parse_schema
from job2.dal import local_disk
import json
from typing import List, Dict, Any


def save_json_to_avro(raw_dir: str, stg_dir: str) -> None:
    """
    Read all JSON files from raw_dir and save as Avro in stg_dir.
    """
    local_disk.prepare_directory(stg_dir)

    json_files = list(Path(raw_dir).glob("*.json"))
    if not json_files:
        print("No JSON files found in raw_dir")
        return

    for i, json_file in enumerate(json_files, start=1):
        with json_file.open("r", encoding="utf-8") as f:
            records: List[Dict[str, Any]] = json.load(f)

        if not records:
            continue

        # Create simple Avro schema based on first record
        sample = records[0]
        schema = {
            "name": "Sales",
            "type": "record",
            "fields": [{"name": k, "type": "string" if isinstance(v, str) else "int"} for k, v in sample.items()]
        }
        parsed_schema = parse_schema(schema)

        avro_file = Path(stg_dir) / f"sales_{i}.avro"
        with avro_file.open("wb") as out:
            writer(out, parsed_schema, records)
