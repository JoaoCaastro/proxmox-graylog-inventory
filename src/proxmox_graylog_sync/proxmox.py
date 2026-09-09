import logging
from typing import Any

import requests
from proxmoxer import ProxmoxAPI
from proxmoxer.core import AuthenticationError

logger = logging.getLogger(__name__)


def create_client(
    host: str,
    user: str,
    token_name: str,
    token_value: str,
    verify_ssl: bool = True,
    port: int = 8006,
) -> ProxmoxAPI:
    return ProxmoxAPI(
        host,
        user=user,
        token_name=token_name,
        token_value=token_value,
        verify_ssl=verify_ssl,
        port=port,
    )


def connect_to_cluster(
    endpoints: list[str],
    user: str,
    token_name: str,
    token_value: str,
    verify_ssl: bool,
    port: int,
) -> tuple[ProxmoxAPI, str]:
    last_error: BaseException | None = None

    for host in endpoints:
        try:
            logger.info(
                "Trying Proxmox endpoint host=%s port=%s",
                host,
                port,
            )

            client = create_client(
                host=host,
                user=user,
                token_name=token_name,
                token_value=token_value,
                verify_ssl=verify_ssl,
                port=port,
            )

            client.version.get()

            logger.info(
                "Connected to Proxmox endpoint host=%s",
                host,
            )

            return client, host

        except (
            requests.exceptions.ConnectionError,
            requests.exceptions.Timeout,
            requests.exceptions.SSLError,
            AuthenticationError,
        ) as exc:
            last_error = exc

            logger.warning(
                "Proxmox endpoint unavailable host=%s error=%s",
                host,
                exc,
            )

    raise ConnectionError(f"Unable to connect to any Proxmox endpoint: {endpoints}") from last_error


def get_virtual_machines(
    client: ProxmoxAPI,
) -> list[dict[str, Any]]:
    raw_resources: Any = client.cluster.resources.get(type="vm")

    if not isinstance(raw_resources, list):
        raise TypeError("Unexpected response type from Proxmox API: expected list")

    resources: list[dict[str, Any]] = []

    for resource in raw_resources:
        if not isinstance(resource, dict):
            continue

        if resource.get("type") not in {"qemu", "lxc"}:
            continue

        if resource.get("template", 0) == 1:
            continue

        resources.append(resource)

    return resources
