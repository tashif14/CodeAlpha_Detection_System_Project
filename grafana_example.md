# Grafana Visualization Notes

This file explains one way to visualize Snort alerts in Grafana:
1. Send Snort alerts into Elasticsearch (via Logstash) or into a time-series DB (InfluxDB/Postgres).
2. Create a dashboard with panels:
   - Time series: number of alerts per minute (group by rule id or msg)
   - Top attacker IPs: table showing src_ip counts
   - Alert types breakdown: pie chart by rule msg or SID
3. For Grafana, connect to your Elasticsearch/InfluxDB data source and build queries to aggregate counts.
