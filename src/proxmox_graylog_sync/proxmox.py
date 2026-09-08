from typing import Any

from proxmoxer import ProxmoxAPI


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

        resources.append(resource)

    return resources
