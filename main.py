
from src.scanner.network import get_network_info
from src.scanner.arp_scanner import scan_network
from src.scanner.manufacturer import get_manufacturer


def main():
    print("\n========== NETMAPPER ==========")

    info = get_network_info()

    print(f"Machine : {info['hostname']}")
    print(f"Adresse IP : {info['ip']}")
    print(f"Reseau : {info['network']}")

    devices = scan_network(info["network"])

    print("\n========== APPAREILS DETECTES ==========\n")

    if not devices:
        print("Aucun appareil detecte.")
        return

    print(f"{'IP':<18} {'MAC':<20} {'FABRICANT'}")
    print("-" * 65)

    for device in devices:
        manufacturer = get_manufacturer(device["mac"])

        print(
            f"{device['ip']:<18} "
            f"{device['mac']:<20} "
            f"{manufacturer}"
        )

    print(f"\nTotal : {len(devices)} appareils detectes")


if __name__ == "__main__":
    main()
