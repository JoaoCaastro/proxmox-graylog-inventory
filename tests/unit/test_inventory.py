from typing import Any

import pytest

from proxmox_graylog_sync.inventory import normalize_vm, validate_inventory


def test_normalize_vm() -> None:
    vm: dict[str, Any] = {
        "vmid": 502,
        "name": "PABX-INTERFONE-SAMANTHA3",
        "node": "pve01",
        "type": "qemu",
        "status": "running",
    }

    result = normalize_vm(
        vm,
        environment="xturbo",
        pbs="pbs01",
    )

    assert result["key"] == "pbs01:vm-502"
    assert result["vmid"] == 502
    assert result["name"] == "PABX-INTERFONE-SAMANTHA3"
    assert result["node"] == "pve01"
    assert result["environment"] == "xturbo"
    assert result["pbs"] == "pbs01"
    assert result["type"] == "qemu"
    assert result["status"] == "running"


def test_normalize_vm_without_name() -> None:
    vm: dict[str, Any] = {
        "vmid": 502,
        "node": "pve01",
        "type": "qemu",
        "status": "running",
    }

    result = normalize_vm(
        vm,
        environment="xturbo",
        pbs="pbs01",
    )

    assert result["name"] == "VM-502"


def test_normalize_vm_lowercases_pbs() -> None:
    vm: dict[str, Any] = {
        "vmid": 502,
        "name": "TEST",
        "type": "qemu",
    }

    result = normalize_vm(
        vm,
        environment="xturbo",
        pbs="PBS01",
    )

    assert result["key"] == "pbs01:vm-502"
    assert result["pbs"] == "pbs01"


def test_validate_valid_inventory() -> None:
    inventory: list[dict[str, Any]] = [
        {"key": "pbs01:vm-502"},
        {"key": "pbs01:vm-503"},
    ]

    validate_inventory(inventory)


def test_validate_empty_inventory() -> None:
    with pytest.raises(
        ValueError,
        match="Inventory cannot be empty",
    ):
        validate_inventory([])


def test_validate_duplicate_lookup_keys() -> None:
    inventory: list[dict[str, Any]] = [
        {"key": "pbs01:vm-502"},
        {"key": "pbs01:vm-502"},
    ]

    with pytest.raises(
        ValueError,
        match="Duplicate lookup keys detected",
    ):
        validate_inventory(inventory)


def test_normalize_lxc_container() -> None:
    container: dict[str, Any] = {
        "vmid": 110,
        "name": "CONTAINER-TEST",
        "node": "pve01",
        "type": "lxc",
        "status": "running",
    }

    result = normalize_vm(
        container,
        environment="xturbo",
        pbs="pbs01",
    )

    assert result["key"] == "pbs01:ct-110"
    assert result["vmid"] == 110
    assert result["name"] == "CONTAINER-TEST"
    assert result["type"] == "lxc"
    assert result["backup_type"] == "ct"


def test_normalize_qemu_vm() -> None:
    vm: dict[str, Any] = {
        "vmid": 147,
        "name": "VM-TEST",
        "type": "qemu",
    }

    result = normalize_vm(
        vm,
        environment="xturbo",
        pbs="pbs03-xturbo",
    )

    assert result["key"] == "pbs03-xturbo:vm-147"
    assert result["backup_type"] == "vm"


def test_normalize_vm_without_type_fails() -> None:
    vm: dict[str, Any] = {
        "vmid": 502,
        "name": "TEST",
    }

    with pytest.raises(
        ValueError,
        match="Unsupported Proxmox resource type: unknown",
    ):
        normalize_vm(
            vm,
            environment="xturbo",
            pbs="pbs01",
        )
