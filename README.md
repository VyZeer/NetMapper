# NetMapper

**A desktop network discovery and monitoring tool built with Python.**

Made by **Chaiiim** © 2026

---

## Overview

NetMapper is a desktop application designed to discover and identify devices connected to a local network.

Built with Python and PySide6, it provides a graphical interface to scan a network, retrieve device information and identify manufacturers.

## Features

- **Network discovery:** Detect devices connected to the local network using ARP scanning.
- **IP detection:** Retrieve local IP addresses of discovered devices.
- **MAC address detection:** Identify the MAC addresses of network devices.
- **Manufacturer identification:** Retrieve manufacturer information using MAC addresses.
- **Hostname resolution:** Attempt to retrieve device hostnames.
- **Device classification:** Estimate device categories based on hostname and manufacturer.
- **Device details:** Display detailed information about discovered devices.
- **CSV export:** Export scan results for further analysis.
- **Background scanning:** Perform scans without freezing the graphical interface.

## Technologies

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| PySide6 | Desktop graphical interface |
| Scapy | ARP network scanning |
| manuf | MAC manufacturer identification |
| CSV | Export scan results |

## Project Structure

```text
NetMapper/
│
├── gui/
│   ├── dashboard.py
│   ├── device_classifier.py
│   └── scan_worker.py
│
├── src/
│   └── scanner/
│       ├── arp_scanner.py
│       ├── manufacturer.py
│       └── network.py
│
├── data/
├── tests/
│
├── desktop.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### Requirements

- Windows 10 or Windows 11
- Python 3.12 or later
- Npcap installed with WinPcap API-compatible mode
- Administrator privileges may be required for network scanning.

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/NetMapper.git
cd NetMapper
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Launch NetMapper

```bash
python desktop.py
```

## How It Works

1. Launch the application.
2. Click on **SCAN NETWORK**.
3. NetMapper discovers devices on the local network.
4. Device information is displayed in the dashboard.
5. Double-click a device to view its details.
6. Export the results using the CSV export button.

## Limitations

- Device classification is heuristic-based and may not always be accurate.
- Some devices do not expose their hostname.
- Manufacturer identification depends on available MAC address vendor information.
- Devices using randomized MAC addresses may not be identified correctly.
- ARP scanning only discovers devices reachable on the local network segment.

## Security and Responsible Use

NetMapper is intended for educational purposes and authorized network diagnostics.

Only scan networks you own or have explicit permission to analyze.

## Author

**Chaiiim**

Engineering student — Computer Science

Made with Python and curiosity.

© 2026 Chaiiim. All rights reserved.