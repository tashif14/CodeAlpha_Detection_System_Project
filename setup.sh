#!/bin/bash
# Convenience setup script (Ubuntu/Debian) — run as root or with sudo
set -e
echo "Updating packages..."
apt update && apt upgrade -y

echo "Install common dependencies..."
apt install -y build-essential libpcap-dev libpcre3-dev zlib1g-dev           gcc make libdumbnet-dev bison flex liblzma-dev openssl libssl-dev           pkg-config git tcpdump ufw python3 python3-pip

echo "Install Snort from apt (quick) or follow source install steps if needed..."
apt install -y snort

echo "Create directories..."
mkdir -p /etc/snort/rules
mkdir -p /var/log/snort
mkdir -p /opt/nids/scripts

echo "Copy sample configs from the source folder to /etc/snort (manually if needed)"
echo "Setup completed. Edit /etc/snort/snort.conf and /etc/snort/rules/local.rules as required."
