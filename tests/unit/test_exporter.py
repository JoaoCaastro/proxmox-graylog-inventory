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


def test_export_csv_uses_lf_line_endings(
    tmp_path: Path,
) -> None:
    output_file = tmp_path / "proxmox-vms.csv"

    inventory: list[dict[str, Any]] = [
        {
            "key": "pbs03-xturbo:vm-1099",
            "name": "TESTE-BACKUP-RENAMED",
        }
    ]

    export_csv(
        inventory,
        str(output_file),
    )

    content = output_file.read_bytes()

    assert b"\r\n" not in content
    assert b"\n" in content
