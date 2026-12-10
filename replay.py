#!/usr/bin/env python3

from scapy.all import rdpcap
import argparse
import time


def main():

    parser = argparse.ArgumentParser(
        description="PCAP Replay Module"
    )

    parser.add_argument(
        "--pcap",
        required=True,
        help="PCAP file to replay"
    )

    parser.add_argument(
        "--delay",
        type=float,
        default=0.1,
        help="Delay between packets"
    )

    args = parser.parse_args()

    packets = rdpcap(args.pcap)

    print("=" * 60)
    print(" Network Recon-to-Detection Lab")
    print(" PCAP Replay Module")
    print("=" * 60)

    print(f"[+] Loaded {len(packets)} packets")
    print(f"[+] Delay  : {args.delay} sec\n")

    count = 0

    for pkt in packets:

        count += 1

        try:
            src = pkt.src if hasattr(pkt, "src") else "Unknown"
            dst = pkt.dst if hasattr(pkt, "dst") else "Unknown"

            print(
                f"[{count}] "
                f"{src} -> {dst}"
            )

        except Exception:
            print(f"[{count}] Packet")

        time.sleep(args.delay)

    print("\n[+] Replay Complete")
    print(f"[+] Total Packets Replayed : {count}")


if __name__ == "__main__":
    main()
