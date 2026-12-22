
import socket

from PySide6.QtCore import QThread, Signal

from src.scanner.network import get_network_info
from src.scanner.arp_scanner import scan_network
from src.scanner.manufacturer import get_manufacturer
from gui.device_classifier import classify_device


class ScanWorker(QThread):

    scan_finished = Signal(dict, list)
    scan_error = Signal(str)

    def run(self):
        try:
            network_info = get_network_info()
            devices = scan_network(network_info["network"])

            for device in devices:

                device["manufacturer"] = get_manufacturer(
                    device["mac"]
                )

                try:
                    hostname = socket.gethostbyaddr(
                        device["ip"]
                    )[0]
                except (socket.herror, socket.gaierror, OSError):
                    hostname = "Unknown"

                device["hostname"] = hostname

                device["type"] = classify_device(
                    hostname,
                    device["manufacturer"]
                )

            self.scan_finished.emit(network_info, devices)

        except Exception as error:
            self.scan_error.emit(str(error))
