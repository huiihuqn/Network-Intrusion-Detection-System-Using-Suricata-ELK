## Features

- Real-time intrusion detection with Suricata
- Log collection using Filebeat
- Data processing through Logstash
- Data visualization with Kibana Dashboard
- Telegram alert notification
- Detection of:
  - TCP SYN Scan
  - Port Scan
  - ICMP Flood
  - UDP Flood
  - HTTP Flood
# Network Intrusion Detection System Using Suricata, ELK Stack and Telegram Alert

## Overview

This project implements a real-time Intrusion Detection System (IDS) using Suricata, Elasticsearch, Kibana and Telegram Bot.

## Architecture

Kali Linux
    |
    v
Suricata IDS
    |
eve.json
    |
Filebeat
    |
Elasticsearch
    |
Kibana Dashboard
    |
Telegram Alert

## Features

- Real-time attack detection
- TCP SYN Scan detection
- ICMP Flood detection
- Port Scan detection
- Telegram notifications
- Interactive Kibana Dashboard

## Technologies

- Ubuntu Server 22.04
- Suricata IDS
- Elasticsearch
- Kibana
- Filebeat
- Python
- Telegram Bot API

## Attack Scenarios

### Nmap Scan

```bash
nmap -sS 192.168.56.103
```

### ICMP Flood

```bash
ping -f 192.168.56.103
```

### SYN Flood

```bash
hping3 -S --flood 192.168.56.103
```

## Screenshots

Dashboard screenshots are available in the screenshots folder.
