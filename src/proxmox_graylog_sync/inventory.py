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

    return {
        "key": f"{pbs.lower()}:vm-{vmid}",
        "vmid": vmid,
        "name": name,
        "node": str(vm.get("node", "unknown")),
        "environment": environment,
        "pbs": pbs.lower(),
        "type": str(vm.get("type", "unknown")),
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
