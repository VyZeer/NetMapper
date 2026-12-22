
from manuf import manuf

# Initialisation de la base des fabricants
mac_parser = manuf.MacParser()


def get_manufacturer(mac_address):
    """
    Recherche le fabricant correspondant
    a une adresse MAC.
    """

    try:
        manufacturer = mac_parser.get_manuf(mac_address)

        if manufacturer:
            return manufacturer

        return "Inconnu"

    except Exception:
        return "Inconnu"
