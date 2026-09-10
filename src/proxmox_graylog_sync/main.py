import logging
import os
from typing import Any

from proxmox_graylog_sync.config import load_config
from proxmox_graylog_sync.exporter import export_csv
from proxmox_graylog_sync.inventory import normalize_vm, validate_inventory
from proxmox_graylog_sync.proxmox import connect_to_cluster, get_virtual_machines

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s %(message)s",
)

logger = logging.getLogger(__name__)


def main() -> int:
    try:
        logger.info("Starting Proxmox inventory synchronization")

        config = load_config()

        inventory: list[dict[str, Any]] = []

        for environment in config["proxmox"]:
            cluster_name = environment["name"]

            logger.info(
                "Starting cluster inventory cluster=%s",
                cluster_name,
            )

            token_name_env = environment["token_name_env"]
            token_secret_env = environment["token_secret_env"]

            token_name = os.getenv(token_name_env)
            token_secret = os.getenv(token_secret_env)

            if not token_name:
                raise RuntimeError(f"Environment variable {token_name_env} is not defined")

            if not token_secret:
                raise RuntimeError(f"Environment variable {token_secret_env} is not defined")

            verify_ssl = environment.get(
                "verify_ssl",
                True,
            )

            if not verify_ssl:
                logger.warning(
                    "TLS certificate verification disabled cluster=%s",
                    cluster_name,
                )

            client, connected_host = connect_to_cluster(
                endpoints=environment["endpoints"],
                user=environment["user"],
                token_name=token_name,
                token_value=token_secret,
                verify_ssl=verify_ssl,
                port=environment.get("port", 8006),
            )

            resources = get_virtual_machines(client)

            logger.info(
                "Cluster inventory collected cluster=%s endpoint=%s vm_count=%d",
                cluster_name,
                connected_host,
                len(resources),
            )

            for vm in resources:
                for pbs in environment["pbs"]:
                    inventory.append(
                        normalize_vm(
                            vm,
                            cluster_name,
                            pbs,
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
