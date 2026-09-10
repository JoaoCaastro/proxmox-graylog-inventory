import os
from pathlib import Path
from typing import Any

import yaml

DEFAULT_CONFIG_PATH = "/etc/proxmox-graylog-sync/config.yaml"


def get_config_path() -> Path:
    return Path(
        os.getenv(
            "PROXMOX_GRAYLOG_SYNC_CONFIG",
            DEFAULT_CONFIG_PATH,
        )
    )


def load_config(
    path: str = DEFAULT_CONFIG_PATH,
) -> dict[str, Any]:
    config_path = Path(path)

    if not config_path.exists():
        raise FileNotFoundError(f"Configuration file not found: {config_path}")

    with config_path.open(
        "r",
        encoding="utf-8",
    ) as file:
        raw_config: Any = yaml.safe_load(file)

    if raw_config is None:
        raise ValueError("Configuration file is empty")

    if not isinstance(raw_config, dict):
        raise TypeError("Configuration root must be a mapping")

    config: dict[str, Any] = raw_config

    if config.get("version") != 1:
        raise ValueError("Unsupported configuration version")

    if "inventory" not in config:
        raise ValueError("Missing 'inventory' configuration")

    if "proxmox" not in config:
        raise ValueError("Missing 'proxmox' configuration")

    if not isinstance(config["proxmox"], list):
        raise TypeError("'proxmox' configuration must be a list")

    if not config["proxmox"]:
        raise ValueError("'proxmox' configuration cannot be empty")

    return config
