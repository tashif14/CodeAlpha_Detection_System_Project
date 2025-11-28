# NIDS Project — Source Code Folder
Contents:
- README.md                 : This file
- setup.sh                  : Convenience script to install dependencies and prepare the sensor (Ubuntu/Debian)
- snort/snort.conf          : Example minimal Snort configuration (adjust HOME_NET and paths)
- snort/rules/local.rules   : Example custom Snort rules used for testing
- scripts/alert_watcher.py  : Python script that tails Snort alert file and triggers actions
- scripts/block_on_alert.sh : Example bash helper to block attacker IP using ufw
- systemd/snort-alert-watcher.service : systemd unit to run the watcher as a service
- logstash/snort_logstash.conf : Example Logstash pipeline to parse Snort unified2/plain alerts (basic)
- visualizations/grafana_example.md : Notes for exporting alerts to a DB for Grafana
- examples/test_packets.pcap : (placeholder) instructions to generate test traffic using tcpreplay
