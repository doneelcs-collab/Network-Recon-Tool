# Network Recon Tool

A lightweight Python-based network reconnaissance tool built as part of a home lab project focused on network traffic analysis and security fundamentals.

## What it does

- Resolves a hostname to its IP address
- Scans common ports using Python's `socket` library to identify open services
- Optionally runs an Nmap scan for deeper service version detection
- Saves a plain text report of findings

## Why I built this

As part of my Network Traffic Analysis & Recon Lab, I wanted to understand what happens at the socket level during host discovery and port scanning — rather than just running Nmap as a black box. Building this helped me understand how TCP connections work, what open vs closed ports look like programmatically, and how recon tools map to MITRE ATT&CK Reconnaissance tactics.

## Usage

```bash
# Basic port scan
python recon.py 192.168.1.1

# Port scan + Nmap service detection
python recon.py 192.168.1.1 --nmap
```

## Example output

```
==================================================
       Network Recon Tool
       For lab and educational use only
==================================================

[+] Target: 192.168.1.1
[+] Resolved IP: 192.168.1.1

[*] Scanning ports on 192.168.1.1...
[*] Started at: 2026-02-10 14:22:01

  [OPEN] Port 22 -- ssh
  [OPEN] Port 80 -- http

[+] Report saved to report_192.168.1.1_20260210_142201.txt
```

## Requirements

- Python 3.x
- Nmap (optional, only needed for `--nmap` flag)

## Disclaimer

This tool is intended for use in isolated lab environments only. Do not run against systems you do not own or have explicit permission to test.
