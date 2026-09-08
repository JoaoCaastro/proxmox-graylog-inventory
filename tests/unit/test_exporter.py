import csv
from pathlib import Path
from typing import Any

from proxmox_graylog_sync.exporter import export_csv


def test_export_csv(tmp_path: Path) -> None:
    output_file = tmp_path / "proxmox-vms.csv"

    inventory: list[dict[str, Any]] = [
        {
            "key": "pbs01:vm-502",
            "name": "PABX-INTERFONE-SAMANTHA3",
        },
        {
            "key": "pbs01:vm-503",
            "name": "PABX-INTERFONES",
        },
    ]

    export_csv(
        inventory,
        str(output_file),
    )

    assert output_file.exists()

    with output_file.open(
        "r",
        encoding="utf-8",
        newline="",
    ) as file:
        rows = list(csv.reader(file))

    assert rows == [
        ["key", "value"],
        ["pbs01:vm-502", "PABX-INTERFONE-SAMANTHA3"],
        ["pbs01:vm-503", "PABX-INTERFONES"],
    ]


def test_export_csv_creates_parent_directory(tmp_path: Path) -> None:
    output_file = tmp_path / "nested" / "inventory" / "proxmox-vms.csv"

    inventory: list[dict[str, Any]] = [
        {
            "key": "pbs01:vm-502",
            "name": "PABX",
        },
    ]

    export_csv(
        inventory,
        str(output_file),
    )

    assert output_file.exists()
    assert output_file.parent.exists()
