from pathlib import Path
from typing import Any

import yaml


DEFAULT_CONFIG_PATH = "/app/config/config.yaml"


def load_config(
    path: str = DEFAULT_CONFIG_PATH,
) -> dict[str, Any]:
    config_path = Path(path)

    if not config_path.exists():
        raise FileNotFoundError(
            f"Configuration file not found: {config_path}"
        )

    with config_path.open(
        "r",
        encoding="utf-8",
    ) as file:
        config = yaml.safe_load(file)

    if not config:
        raise ValueError("Configuration file is empty")

    return config