# Task 2 – Network Intrusion Detection System (NIDS)

## Project Overview
This project implements a basic Network Intrusion Detection System using Snort 3 on Kali Linux. It monitors network traffic and generates alerts based on custom detection rules.

## Tools Used
- Kali Linux
- Snort 3
- Netcat
- ICMP, TCP and UDP protocols

## Detection Rules

Three custom Snort rules were created:

| Protocol | Detection |
|---|---|
| ICMP | ICMP Echo Request |
| TCP | TCP SYN packets |
| UDP | UDP packets |

## Testing and Validation

The Snort configuration and custom rules were validated successfully with zero warnings.

Live traffic tests were performed for:
- ICMP using ping
- TCP SYN using Netcat
- UDP using Netcat

## Evidence

The `evidence` folder contains:
- `alert_fast.txt` – Combined detection alerts.
- `icmp_alerts.txt` – ICMP detection alerts.
- `tcp_alerts.txt` – TCP SYN detection alerts.
- `udp_alerts.txt` – UDP detection alerts.

## Learning Outcomes
- Understanding how NIDS monitors network traffic.
- Writing custom Snort detection rules.
- Monitoring ICMP, TCP and UDP traffic.
- Validating configurations and analysing security alerts.
- Saving detection logs for evidence.

## Limitations
This is a basic detection project. It generates alerts but does not automatically block network traffic. The UDP rule is broad and can also detect legitimate UDP traffic.

**Internship:** CodSoft Cyber Security Internship  
**Task:** Task 2 – Network Intrusion Detection System

## Project Demonstration

A screen-recorded demonstration of the Network Intrusion Detection System, showing Snort configuration, custom detection rules, live traffic testing, and generated alerts.

**Demo Video:** https://lnkd.in/p/gRu6B8Nz
