#!/bin/bash
# Block an IP using ufw (example). Run as root or give permission to this script via sudoers.
if [ -z "$1" ]; then
    echo "Usage: block_on_alert.sh <ip>"
    exit 1
fi
IP="$1"
echo "Blocking IP: $IP"
# Check ufw status
if command -v ufw >/dev/null 2>&1; then
    ufw insert 1 deny from $IP to any
    echo "ufw deny rule added for $IP"
else
    # Fallback to iptables
    iptables -I INPUT -s $IP -j DROP
    echo "iptables DROP rule added for $IP"
fi
