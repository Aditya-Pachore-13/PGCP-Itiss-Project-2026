#!/usr/bin/env python3

from scapy.all import sniff, wrpcap, IP
import argparse
from datetime import datetime
from database import connect


def save_packets(packets):

    conn = connect()
    cur = conn.cursor()

    for pkt in packets:

        if pkt.haslayer(IP):

            cur.execute("""
            INSERT INTO packets
            (
            timestamp,
            src_ip,
            dst_ip,
            protocol,
            length
            )
            VALUES (?,?,?,?,?)
            """,
            (
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                pkt[IP].src,
                pkt[IP].dst,
                pkt[IP].proto,
                len(pkt)
            ))

    conn.commit()
    conn.close()



def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--iface",
        required=True
    )

    parser.add_argument(
        "--output",
        default="session.pcap"
    )

    parser.add_argument(
        "--timeout",
        type=int,
        default=20
    )


    args = parser.parse_args()


    print("="*60)
    print(" Network Recon-to-Detection Lab")
    print(" Packet Capture Module")
    print("="*60)


    print(f"[+] Interface : {args.iface}")
    print(f"[+] Output    : {args.output}")
    print(f"[+] Timeout   : {args.timeout}")


    print("\n[*] Capturing packets...")


    packets = sniff(
        iface=args.iface,
        timeout=args.timeout,
        store=True
    )


    wrpcap(
        args.output,
        packets
    )


    print(
        f"\n[+] Packets Captured : {len(packets)}"
    )


    save_packets(packets)


    print("[+] Database Updated")
    print(f"[+] Saved PCAP : {args.output}")



if __name__=="__main__":
    main()
