# 🌐 IP Analyzer

![Python](https://img.shields.io/badge/Python-3-blue?logo=python&logoColor=white)
![Networking](https://img.shields.io/badge/Networking-IP%20Addressing-green)
![Platform](https://img.shields.io/badge/Platform-Cross--Platform-lightgrey)

A Python-based command-line networking tool for IP address validation, classification, and IPv4 subnet calculations.

## 📌 Features

- IPv4 and IPv6 address validation.
- Automatic IP version detection.
- IP address classification:
  - Public
  - Private or Non-Global
  - Loopback
  - Multicast
  - Link-Local
  - Unspecified
- IPv4 subnet calculations.
- Network ID and Broadcast Address.
- Subnet Mask and Wildcard Mask.
- Total and usable host calculation.
- First and last usable host addresses.
- Support for /31 and /32 subnet prefixes.

## ⚙️ Requirements

- Python 3
- No external libraries required.

## 🚀 Usage

Run the script using the following command:

```bash
python ip_analyzer.py
```

Enter an IP address and a subnet prefix when prompted.

## 💻 Example

### Input

```text
Enter IP Address: 192.168.1.10
Enter Subnet Prefix: 24
```

### Output

```text
==== IP Validation ====

Valid IP Address
IP Version: 4

==== IP Classification ====

Private or Non-Global IP

==== Subnet Calculator ====

CIDR: 192.168.1.0/24
Network ID: 192.168.1.0
Broadcast Address: 192.168.1.255
Subnet Mask: 255.255.255.0
Wildcard Mask: 0.0.0.255
Total Addresses: 256
Usable Hosts: 254
First Host: 192.168.1.1
Last Host: 192.168.1.254
```

## 🛠️ Built With

- Python
- ipaddress (Python Standard Library)

## 🎯 Project Purpose

This project was developed to apply networking fundamentals and Python programming skills through a practical tool that simplifies IP address analysis and subnet calculations.

## 👨‍💻 Author

**Aymen Frewan**

IT Support & Networking | Network Engineering | Hardware Maintenance

[LinkedIn](https://www.linkedin.com/in/aymen-frewan) • [GitHub](https://github.com/khlfaymen97-svg)
