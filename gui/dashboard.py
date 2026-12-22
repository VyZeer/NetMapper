
import csv
from datetime import datetime

from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QFrame, QTableWidget,
    QTableWidgetItem, QHeaderView, QMessageBox,
    QFileDialog
)

from gui.scan_worker import ScanWorker


class Dashboard(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("NetMapper")
        self.setMinimumSize(1100, 700)

        self.worker = None
        self.devices = []
        self.network_info = {}

        # GLOBAL STYLE
        self.setStyleSheet("""
            QMainWindow {
                background-color: #0f172a;
            }

            QWidget {
                color: #e2e8f0;
                font-family: Segoe UI;
            }

            QFrame#sidebar {
                background-color: #111827;
                border-right: 1px solid #263244;
            }

            QLabel#title {
                font-size: 25px;
                font-weight: bold;
                color: #38bdf8;
            }

            QLabel#subtitle {
                color: #94a3b8;
                font-size: 13px;
            }

            QFrame#stat {
                background-color: #1e293b;
                border: 1px solid #334155;
                border-radius: 12px;
            }

            QLabel#stat_value {
                font-size: 23px;
                font-weight: bold;
            }

            QPushButton {
                background-color: #0284c7;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 11px 17px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #0369a1;
            }

            QPushButton:disabled {
                background-color: #475569;
                color: #cbd5e1;
            }

            QPushButton#export {
                background-color: #334155;
            }

            QPushButton#export:hover {
                background-color: #475569;
            }

            QTableWidget {
                background-color: #1e293b;
                alternate-background-color: #243247;
                border: 1px solid #334155;
                border-radius: 10px;
                gridline-color: #334155;
                selection-background-color: #075985;
            }

            QHeaderView::section {
                background-color: #334155;
                padding: 10px;
                border: none;
                font-weight: bold;
            }
        """)

        # MAIN WINDOW
        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # SIDEBAR
        sidebar = QFrame()
        sidebar.setObjectName("sidebar")
        sidebar.setFixedWidth(220)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(20, 25, 20, 20)

        logo = QLabel("NETMAPPER")
        logo.setStyleSheet("""
            font-size: 21px;
            font-weight: bold;
            color: #38bdf8;
        """)

        sidebar_layout.addWidget(logo)
        sidebar_layout.addSpacing(35)

        for name in ["Dashboard", "Devices", "Settings"]:
            item = QLabel("   " + name)
            item.setStyleSheet("""
                font-size: 15px;
                padding: 12px;
                color: #cbd5e1;
            """)
            sidebar_layout.addWidget(item)

        sidebar_layout.addStretch()

        version = QLabel("NETMAPPER v1.0")
        version.setStyleSheet("color: #64748b; font-size: 11px;")

        author = QLabel("Made by Chaiiim © 2026")
        author.setStyleSheet("""
            color: #38bdf8;
            font-size: 11px;
            font-style: italic;
        """)

        sidebar_layout.addWidget(version)
        sidebar_layout.addWidget(author)

        # MAIN CONTENT
        content = QWidget()
        content_layout = QVBoxLayout(content)

        content_layout.setContentsMargins(35, 30, 35, 30)
        content_layout.setSpacing(20)

        # HEADER
        header = QHBoxLayout()

        title_area = QVBoxLayout()

        title = QLabel("Network Dashboard")
        title.setObjectName("title")

        subtitle = QLabel(
            "Monitor and discover devices on your local network"
        )
        subtitle.setObjectName("subtitle")

        title_area.addWidget(title)
        title_area.addWidget(subtitle)

        self.export_button = QPushButton("EXPORT CSV")
        self.export_button.setObjectName("export")
        self.export_button.clicked.connect(self.export_csv)
        self.export_button.setEnabled(False)

        self.scan_button = QPushButton("SCAN NETWORK")
        self.scan_button.clicked.connect(self.start_scan)

        header.addLayout(title_area)
        header.addStretch()
        header.addWidget(self.export_button)
        header.addWidget(self.scan_button)

        content_layout.addLayout(header)

        # STATISTICS
        stats_layout = QHBoxLayout()

        self.devices_value = self.create_stat(
            stats_layout, "DEVICES FOUND", "0"
        )

        self.network_value = self.create_stat(
            stats_layout, "LOCAL NETWORK", "Not scanned"
        )

        self.status_value = self.create_stat(
            stats_layout, "SCAN STATUS", "Ready"
        )

        content_layout.addLayout(stats_layout)

        # LAST SCAN
        self.last_scan_label = QLabel("Last scan: Never")
        self.last_scan_label.setStyleSheet(
            "color: #94a3b8; font-size: 12px;"
        )

        content_layout.addWidget(self.last_scan_label)

        # TABLE HEADER
        table_title = QLabel("Detected devices")
        table_title.setStyleSheet(
            "font-size: 18px; font-weight: bold;"
        )

        content_layout.addWidget(table_title)

        # DEVICES TABLE
        self.table = QTableWidget()
        self.table.setColumnCount(5)

        self.table.setHorizontalHeaderLabels([
            "DEVICE TYPE",
            "HOSTNAME",
            "IP ADDRESS",
            "MAC ADDRESS",
            "MANUFACTURER"
        ])

        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.Stretch
        )

        self.table.setEditTriggers(
            QTableWidget.EditTrigger.NoEditTriggers
        )

        self.table.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )

        self.table.setAlternatingRowColors(True)

        self.table.cellDoubleClicked.connect(
            self.show_device_details
        )

        content_layout.addWidget(self.table)

        main_layout.addWidget(sidebar)
        main_layout.addWidget(content)

    # CREATE STATISTICS CARDS
    def create_stat(self, layout, label, value):

        card = QFrame()
        card.setObjectName("stat")

        card_layout = QVBoxLayout(card)

        name = QLabel(label)
        name.setStyleSheet(
            "color: #94a3b8; font-size: 11px;"
        )

        number = QLabel(value)
        number.setObjectName("stat_value")

        card_layout.addWidget(name)
        card_layout.addWidget(number)

        layout.addWidget(card)

        return number

    # START NETWORK SCAN
    def start_scan(self):

        self.scan_button.setEnabled(False)
        self.scan_button.setText("SCANNING...")

        self.export_button.setEnabled(False)
        self.status_value.setText("Scanning")

        self.worker = ScanWorker()

        self.worker.scan_finished.connect(
            self.display_devices
        )

        self.worker.scan_error.connect(
            self.display_error
        )

        self.worker.start()

    # DISPLAY DETECTED DEVICES
    def display_devices(self, network_info, devices):

        self.devices = devices
        self.network_info = network_info

        self.table.setRowCount(0)

        for device in devices:

            row = self.table.rowCount()
            self.table.insertRow(row)

            values = [
                device.get("type", "Unknown"),
                device.get("hostname", "Unknown"),
                device["ip"],
                device["mac"],
                device.get("manufacturer", "Unknown")
            ]

            for column, value in enumerate(values):
                self.table.setItem(
                    row,
                    column,
                    QTableWidgetItem(str(value))
                )

        self.devices_value.setText(str(len(devices)))

        self.network_value.setText(
            network_info["network"]
        )

        self.status_value.setText("Completed")

        scan_time = datetime.now().strftime(
            "%d/%m/%Y at %H:%M:%S"
        )

        self.last_scan_label.setText(
            f"Last scan: {scan_time}"
        )

        self.scan_button.setEnabled(True)
        self.scan_button.setText("SCAN NETWORK")

        self.export_button.setEnabled(bool(devices))

        self.worker = None

    # SHOW DEVICE DETAILS
    def show_device_details(self, row, column):

        if row >= len(self.devices):
            return

        device = self.devices[row]

        details = (
            f"DEVICE TYPE: {device.get('type', 'Unknown')}\n\n"
            f"HOSTNAME: {device.get('hostname', 'Unknown')}\n\n"
            f"IP ADDRESS: {device['ip']}\n\n"
            f"MAC ADDRESS: {device['mac']}\n\n"
            f"MANUFACTURER: "
            f"{device.get('manufacturer', 'Unknown')}"
        )

        QMessageBox.information(
            self,
            "Device details",
            details
        )

    # EXPORT DEVICES TO CSV
    def export_csv(self):

        if not self.devices:
            QMessageBox.warning(
                self,
                "Export",
                "No devices available to export."
            )
            return

        filename, _ = QFileDialog.getSaveFileName(
            self,
            "Export network devices",
            "netmapper_devices.csv",
            "CSV Files (*.csv)"
        )

        if not filename:
            return

        try:
            with open(
                filename,
                "w",
                newline="",
                encoding="utf-8-sig"
            ) as file:

                writer = csv.writer(file, delimiter=";")

                writer.writerow([
                    "Device Type",
                    "Hostname",
                    "IP Address",
                    "MAC Address",
                    "Manufacturer"
                ])

                for device in self.devices:

                    writer.writerow([
                        device.get("type", "Unknown"),
                        device.get("hostname", "Unknown"),
                        device["ip"],
                        device["mac"],
                        device.get("manufacturer", "Unknown")
                    ])

            QMessageBox.information(
                self,
                "Export successful",
                f"Devices successfully exported!\n\n{filename}"
            )

        except OSError as error:
            QMessageBox.critical(
                self,
                "Export error",
                str(error)
            )

    # DISPLAY ERRORS
    def display_error(self, error):

        self.status_value.setText("Error")

        self.scan_button.setEnabled(True)
        self.scan_button.setText("SCAN NETWORK")

        self.export_button.setEnabled(bool(self.devices))

        self.worker = None

        QMessageBox.critical(
            self,
            "Scan error",
            f"Unable to scan the network:\n{error}"
        )
