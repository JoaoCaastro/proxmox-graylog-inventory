from collections import Counter
from typing import Any


def normalize_vm(
    vm: dict[str, Any],
    environment: str,
    pbs: str,
) -> dict[str, Any]:
    vmid = int(vm["vmid"])

    name = str(vm.get("name", "")).strip()

    if not name:
        name = f"VM-{vmid}"

    resource_type = str(vm.get("type", "unknown")).lower()

    if resource_type == "qemu":
        backup_type = "vm"
    elif resource_type == "lxc":
        backup_type = "ct"
    else:
        raise ValueError(f"Unsupported Proxmox resource type: {resource_type}")

    return {
        "key": f"{pbs.lower()}:{backup_type}-{vmid}",
        "vmid": vmid,
        "name": name,
        "node": str(vm.get("node", "unknown")),
        "environment": environment,
        "pbs": pbs.lower(),
        "type": resource_type,
        "backup_type": backup_type,
        "status": str(vm.get("status", "unknown")),
    }


def validate_inventory(
    records: list[dict[str, Any]],
) -> None:
    if not records:
        raise ValueError("Inventory cannot be empty")

    keys = [str(record["key"]) for record in records]

    duplicates = [key for key, count in Counter(keys).items() if count > 1]

    if duplicates:
        raise ValueError("Duplicate lookup keys detected: " + ", ".join(sorted(duplicates)))
