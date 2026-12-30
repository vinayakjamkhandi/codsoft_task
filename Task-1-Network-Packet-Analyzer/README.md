# Task 1: Network Packet Analyzer

## Overview
This project was developed as part of my **CODSOFT Cyber Security Internship**.

The Network Packet Analyzer is a Python-based tool that captures and inspects live network traffic using the Scapy library. It helps understand how different network protocols communicate by displaying important packet information.

## Technologies Used
- Python 3
- Scapy
- Kali Linux

## Features
- Captures live network packets.
- Identifies TCP, UDP, ICMP, and other IPv4 traffic.
- Displays source and destination IP addresses.
- Displays source and destination ports for TCP and UDP.
- Displays ICMP Type and Code.
- Detects DNS packets and displays available query and answer information.
- Displays TCP, UDP, and ICMP payload sizes when present.

## How It Works
The program captures 10 packets on the `eth0` network interface.

For each captured IPv4 packet, it:
1. Extracts source and destination IP addresses.
2. Identifies the network protocol.
3. Extracts port information where applicable.
4. Checks for ICMP-specific information.
5. Inspects DNS query and answer information when available.
6. Displays payload size information when present.

## Installation

Install Scapy:

```bash
sudo apt update
sudo apt install python3-scapy
```

Alternatively:

```bash
pip install scapy
```

## Usage

Run the program with administrator privileges:

```bash
sudo python3 packet_test.py
```

The program captures 10 packets from the `eth0` interface and displays their details in the terminal.

## Testing

The analyzer was tested with different types of network traffic:

**ICMP traffic:**
```bash
ping -c 5 1.1.1.1
```

**DNS traffic:**
```bash
dig example.com @8.8.8.8
```

**TCP traffic:**
```bash
curl -4 --http1.1 https://example.com
```

## Learning Outcomes
Through this project, I gained practical experience with:
- Live packet capture using Scapy.
- Understanding TCP, UDP, ICMP, and DNS traffic.
- Extracting information from IPv4 packets.
- Inspecting packet layers and payloads.
- Working with network traffic in Kali Linux.

## Note
This project was developed for educational purposes. Capture and inspect network traffic only on systems and networks where you have permission.
## Project Demonstration

Watch the project demonstration video on LinkedIn to see the Network Packet Analyzer capturing and inspecting live network traffic.

**[Watch the Project Demonstration on LinkedIn](https://lnkd.in/p/gkuEEuza)**

---
**CODSOFT Cyber Security Internship — Task 1**
