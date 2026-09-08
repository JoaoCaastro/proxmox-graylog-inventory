import logging
import os
import sys

from proxmox_graylog_sync.config import load_config
from proxmox_graylog_sync.exporter import export_csv
from proxmox_graylog_sync.inventory import normalize_vm, validate_inventory
from proxmox_graylog_sync.proxmox import create_client, get_virtual_machines


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)

logger = logging.getLogger(__name__)


def main() -> int:
    try:
        logger.info("Starting Proxmox inventory synchronization")

        config = load_config()

        inventory = []

        for environment in config["proxmox"]:
            logger.info(
                "Connecting to Proxmox environment=%s host=%s",
                environment["name"],
                environment["host"],
            )

            token_name_env = environment["token_name_env"]
            token_secret_env = environment["token_secret_env"]

            token_name = os.getenv(token_name_env)
            token_secret = os.getenv(token_secret_env)

            if not token_name:
                raise RuntimeError(
                    f"Environment variable {token_name_env} is not defined"
                )

            if not token_secret:
                raise RuntimeError(
                    f"Environment variable {token_secret_env} is not defined"
                )

            client = create_client(
                host=environment["host"],
                user=environment["user"],
                token_name=token_name,
                token_value=token_secret,
                verify_ssl=environment.get("verify_ssl", True),
                port=environment.get("port", 8006),
            )

            resources = get_virtual_machines(client)

            logger.info(
                "Proxmox environment=%s returned %d VMs",
                environment["name"],
                len(resources),
            )

            for vm in resources:
                inventory.append(
                    normalize_vm(
                        vm,
                        environment["name"],
                        environment["pbs"],
                    )
                )

        validate_inventory(inventory)

        output_file = config["inventory"]["output_file"]

        export_csv(
            inventory,
            output_file,
        )

        logger.info(
            "Inventory synchronization completed vm_count=%d output=%s",
            len(inventory),
            output_file,
        )

        return 0

    except Exception:
        logger.exception("Inventory synchronization failed")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())