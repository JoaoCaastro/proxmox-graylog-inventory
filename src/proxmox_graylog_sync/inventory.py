def normalize_vm(
    vm: dict,
    environment: str,
    pbs: str,
) -> dict:
    vmid = int(vm["vmid"])

    name = vm.get("name", "").strip()

    if not name:
        name = f"VM-{vmid}"

    return {
        "key": f"{pbs.lower()}:vm-{vmid}",
        "vmid": vmid,
        "name": name,
        "node": vm.get("node", "unknown"),
        "environment": environment,
        "pbs": pbs.lower(),
        "type": vm.get("type", "unknown"),
        "status": vm.get("status", "unknown"),
    }

def validate_inventory(records: list[dict]) -> None:
    if not records:
        raise ValueError("Inventory cannot be empty")

    keys = [record["key"] for record in records]

    if len(keys) != len(set(keys)):
        raise ValueError("Duplicate lookup keys detected")