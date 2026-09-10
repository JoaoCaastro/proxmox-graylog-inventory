import csv
import os
from pathlib import Path
from typing import Any


def export_csv(
    records: list[dict[str, Any]],
    destination: str,
) -> None:
    path = Path(destination)

    path.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    temporary = path.with_suffix(".tmp")

    with temporary.open(
        "w",
        newline="",
        encoding="utf-8",
    ) as file:
        writer = csv.writer(
            file,
            delimiter=",",
            quotechar='"',
            quoting=csv.QUOTE_ALL,
            lineterminator="\n",
        )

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

    os.replace(
        temporary,
        path,
    )
