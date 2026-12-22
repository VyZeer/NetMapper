
from scapy.all import ARP, Ether, srp


def scan_network(network):
    print(f"\n[SCAN] Analyse du reseau : {network}")

    # Creation d'une requete ARP
    arp_request = ARP(pdst=network)

    # Diffusion de la requete sur le reseau local
    broadcast = Ether(dst="ff:ff:ff:ff:ff:ff")

    packet = broadcast / arp_request

    # Envoi et reception des reponses
    answered, unanswered = srp(
        packet,
        timeout=3,
        verbose=False
    )

    devices = []

    for sent, received in answered:
        devices.append({
            "ip": received.psrc,
            "mac": received.hwsrc
        })

    return devices
