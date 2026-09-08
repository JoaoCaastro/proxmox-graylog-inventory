import csv
import os
from pathlib import Path


def export_csv(records: list[dict], destination: str) -> None:
    path = Path(destination)

    path.parent.mkdir(parents=True, exist_ok=True)

    temporary = path.with_suffix(".tmp")

    with temporary.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.writer(file)

        writer.writerow(["key", "value"])

        for record in records:
            writer.writerow(
                [
                    record["key"],
                    record["name"],
                ]
            )

        file.flush()
        os.fsync(file.fileno())

    os.replace(temporary, path)

def validate_inventory(records: list[dict]) -> None:
    if not records:
        raise ValueError("Inventory cannot be empty")

    keys = [record["key"] for record in records]

    if len(keys) != len(set(keys)):
        raise ValueError("Duplicate lookup keys detected")
