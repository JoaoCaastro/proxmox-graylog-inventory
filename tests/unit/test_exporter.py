from pathlib import Path
from typing import Any

from proxmox_graylog_sync.exporter import export_csv


def test_export_csv_uses_double_quotes(
    tmp_path: Path,
) -> None:
    output_file = tmp_path / "proxmox-vms.csv"

    inventory: list[dict[str, Any]] = [
        {
            "key": "pbs01:vm-502",
            "name": "PABX-INTERFONE-SAMANTHA3",
        },
    ]

    export_csv(
        inventory,
        str(output_file),
    )

    content = output_file.read_text(
        encoding="utf-8",
    )

    assert '"key","value"' in content
    assert '"pbs01:vm-502","PABX-INTERFONE-SAMANTHA3"' in content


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
