from typing import Any

from proxmoxer import ProxmoxAPI


def create_client(
    host: str,
    user: str,
    token_name: str,
    token_value: str,
    verify_ssl: bool = False,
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


def get_virtual_machines(client: ProxmoxAPI) -> list[dict[str, Any]]:
    resources = client.cluster.resources.get(type="vm")

    return [
        resource
        for resource in resources
        if resource.get("type") in {"qemu", "lxc"}
    ]

