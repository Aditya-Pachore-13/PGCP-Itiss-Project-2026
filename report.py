import json
import os
from scapy.all import rdpcap

def main():
    pcap_file = "pcaps/session.pcap"
    alert_file = "logs/alerts.json"
    report_file = "logs/report.txt"

    total_packets = 0
    total_alerts = 0
    dns_tunnel_alerts = 0

    if os.path.exists(pcap_file):
        packets = rdpcap(pcap_file)
        total_packets = len(packets)

    if os.path.exists(alert_file):
        with open(alert_file, "r") as f:
            alerts = json.load(f)
            total_alerts = len(alerts)

            for alert in alerts:
                if alert.get("type") == "DNS_TUNNEL":
                    dns_tunnel_alerts += 1

    report = f"""
Packets Analyzed : {total_packets}
Total Alerts     : {total_alerts}
DNS Tunnel Alerts: {dns_tunnel_alerts}
Status           : {"CLEAN" if total_alerts == 0 else "SUSPICIOUS"}
"""

    print(report)

    os.makedirs("logs", exist_ok=True)

    with open(report_file, "w") as f:
        f.write(report)

    print(f"[+] Report saved to {report_file}")

if __name__ == "__main__":
    main()
