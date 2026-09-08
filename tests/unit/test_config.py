from pathlib import Path

import pytest

from proxmox_graylog_sync.config import load_config


def test_load_config(tmp_path: Path) -> None:
    config_file = tmp_path / "config.yaml"

    config_file.write_text(
        """
version: 1

inventory:
  output_file: /tmp/proxmox-vms.csv

proxmox:
  - name: test
    host: 192.168.1.10
    port: 8006
    user: graylog-sync@pve
    token_name_env: PVE_TOKEN_ID
    token_secret_env: PVE_TOKEN_SECRET
    verify_ssl: false
    pbs: pbs01
""",
        encoding="utf-8",
    )

    config = load_config(str(config_file))

    assert config["version"] == 1
    assert config["inventory"]["output_file"] == "/tmp/proxmox-vms.csv"
    assert config["proxmox"][0]["name"] == "test"
    assert config["proxmox"][0]["host"] == "192.168.1.10"
    assert config["proxmox"][0]["verify_ssl"] is False


def test_missing_config() -> None:
    with pytest.raises(
        FileNotFoundError,
        match="Configuration file not found",
    ):
        load_config("/tmp/file-that-does-not-exist.yaml")


def test_empty_config(tmp_path: Path) -> None:
    config_file = tmp_path / "config.yaml"
    config_file.write_text("", encoding="utf-8")

    with pytest.raises(
        ValueError,
        match="Configuration file is empty",
    ):
        load_config(str(config_file))


def test_config_root_must_be_mapping(tmp_path: Path) -> None:
    config_file = tmp_path / "config.yaml"
    config_file.write_text(
        """
- item1
- item2
""",
        encoding="utf-8",
    )

    with pytest.raises(
        TypeError,
        match="Configuration root must be a mapping",
    ):
        load_config(str(config_file))


def test_unsupported_config_version(tmp_path: Path) -> None:
    config_file = tmp_path / "config.yaml"
    config_file.write_text(
        """
version: 2
inventory:
  output_file: /tmp/test.csv
proxmox:
  - name: test
""",
        encoding="utf-8",
    )

    with pytest.raises(
        ValueError,
        match="Unsupported configuration version",
    ):
        load_config(str(config_file))


def test_proxmox_config_must_be_list(tmp_path: Path) -> None:
    config_file = tmp_path / "config.yaml"
    config_file.write_text(
        """
version: 1

inventory:
  output_file: /tmp/test.csv

proxmox:
  name: test
""",
        encoding="utf-8",
    )

    with pytest.raises(
        TypeError,
        match="'proxmox' configuration must be a list",
    ):
        load_config(str(config_file))


def test_proxmox_config_cannot_be_empty(tmp_path: Path) -> None:
    config_file = tmp_path / "config.yaml"
    config_file.write_text(
        """
version: 1

inventory:
  output_file: /tmp/test.csv

proxmox: []
""",
        encoding="utf-8",
    )

    with pytest.raises(
        ValueError,
        match="'proxmox' configuration cannot be empty",
    ):
        load_config(str(config_file))
