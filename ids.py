 #!/usr/bin/env python3

from scapy.all import rdpcap, DNS
from rules import load_rules
from collections import Counter
from datetime import datetime
from database import connect

import argparse
import csv
import json
import math
import os


def shannon_entropy(data):
    if not data:
        return 0

    counts = Counter(data)
    entropy = 0

    for count in counts.values():
        p = count / len(data)
        entropy -= p * math.log2(p)

    return entropy


def save_alerts(alerts):

    os.makedirs("logs", exist_ok=True)

    with open("logs/alerts.json", "w") as f:
        json.dump(alerts, f, indent=4)

    with open("logs/alerts.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Type", "Value", "Entropy"])

        for alert in alerts:
            writer.writerow([
                alert["type"],
                alert["value"],
                alert["entropy"]
            ])


def save_database(alerts):

    conn = connect()
    cur = conn.cursor()

    for alert in alerts:

        cur.execute("""
        INSERT INTO alerts
        (
            timestamp,
            attack,
            severity,
            source,
            destination
        )
        VALUES (?,?,?,?,?)
        """, (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            alert["type"],
            "HIGH",
            "Unknown",
            alert["value"]
        ))

    conn.commit()
    conn.close()


def main():

    parser = argparse.ArgumentParser()
    parser.add_argument("--pcap", required=True)

    args = parser.parse_args()

    rules = load_rules()

    entropy_threshold = float(
        rules.get("DNS_ENTROPY", 3.8)
    )

    packets = rdpcap(args.pcap)

    alerts = []

    print(f"\nLoaded {len(packets)} packets\n")

    for pkt in packets:

        if not pkt.haslayer(DNS):
            continue

        dns = pkt[DNS]

        if dns.qd is None:
            continue

        query = dns.qd.qname.decode(errors="ignore").rstrip(".")

        # Debug
        print(f"DNS Query: {query}")

        label = query.split(".")[0]

        entropy = shannon_entropy(label)

        print(f"Entropy: {entropy:.2f}")

        if entropy > entropy_threshold:

            alert = {
                "type": "DNS_TUNNEL",
                "value": query,
                "entropy": round(entropy, 4)
            }

            alerts.append(alert)

            print(
                f"[ALERT] DNS Tunnel Detected: "
                f"{query} "
                f"(Entropy={entropy:.2f})"
            )

    save_alerts(alerts)
    save_database(alerts)

    print(f"\nAnalysis Complete - {len(alerts)} alerts generated")


if __name__ == "__main__":
    main()
