#!/usr/bin/env python3
"""Simple watcher that tails Snort's alert file (fast file/console) and triggers block script when it sees alerts.
This is a lightweight proof-of-concept. For production, use proper parsing of unified2 or ELSA/ELK pipelines.
Usage:
    python3 alert_watcher.py /var/log/snort/alert
"""
import sys
import time
import subprocess
import re
from pathlib import Path

if len(sys.argv) < 2:
    print("Usage: alert_watcher.py <alert_file>")
    sys.exit(1)

alert_file = Path(sys.argv[1])
if not alert_file.exists():
    print(f"Alert file {alert_file} does not exist.")
    sys.exit(1)

# Regular expression to capture IPv4 addresses in a typical Snort fast alert line.
ip_regex = re.compile(r"(\d{1,3}(?:\.\d{1,3}){3})")

def follow(file):
    file.seek(0,2)
    while True:
        line = file.readline()
        if not line:
            time.sleep(0.2)
            continue
        yield line

def block_ip(ip):
    # Call helper script — adjust path as needed
    try:
        subprocess.run(["/opt/nids/scripts/block_on_alert.sh", ip], check=True)
        print(f"[watcher] blocked {ip}")
    except subprocess.CalledProcessError as e:
        print(f"[watcher] failed to block {ip}: {e}")

with alert_file.open('r', errors='ignore') as fh:
    for line in follow(fh):
        # Look for important rule messages (example: 'Malicious URL Access' or SSH brute force)
        if 'Malicious URL Access' in line or 'Possible SSH brute force' in line:
            m = ip_regex.search(line)
            if m:
                ip = m.group(1)
                print(f"[watcher] alert triggered for IP: {ip}")
                block_ip(ip)
            else:
                print("[watcher] alert matched but no IP found in line:", line.strip())
