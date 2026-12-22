
import socket
import ipaddress


def get_network_info():
    hostname = socket.gethostname()

    # Identifier l'adresse IP utilisée pour sortir du réseau local
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        sock.connect(("8.8.8.8", 80))
        local_ip = sock.getsockname()[0]
    finally:
        sock.close()

    # Sous-réseau provisoire en /24
    network = ipaddress.ip_network(
        f"{local_ip}/24",
        strict=False
    )

    return {
        "hostname": hostname,
        "ip": local_ip,
        "network": str(network),
        "total_hosts": network.num_addresses - 2
    }
