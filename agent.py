import subprocess
import argparse


def run(cmd):
    print(f"\n{'=' * 60}")
    print("Running:", " ".join(cmd))
    print("=" * 60)

    subprocess.run(cmd, check=True)


def main():

    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description="Network Recon Detection Lab Automation"
    )

    parser.add_argument(
        "--target",
        required=True,
        help="Target IP address for port scanning"
    )

    parser.add_argument(
        "--domain",
        required=True,
        help="Domain name for DNS reconnaissance"
    )

    parser.add_argument(
        "--data",
        required=True,
        help="Data to encode for DNS tunnel simulation"
    )

    parser.add_argument(
        "--iface",
        default="eth0",
        help="Network interface (default: eth0)"
    )

    args = parser.parse_args()


    # 1. Capture Packets
    run([
        "sudo",
        "python3",
        "capture.py",
        "--iface",
        args.iface,
        "--output",
        "pcaps/session.pcap",
        "--timeout",
        "120"
    ])

    # 2. DNS Tunnel Simulation
    run([
        "python3",
        "dns_tunnel.py",
        "--data", args.data
    ])

    # 3. Port Scan - Target is dynamic
    run([
        "python3",
        "scanner.py",
        "--target",
        args.target,
        "--start",
        "1",
        "--end",
        "1000"
    ])


    # 4. DNS Recon - Domain is dynamic
    run([
        "python3",
        "dns_recon.py",
        "--domain",
        args.domain
    ])


    # 5. IDS Detection
    run([
        "python3",
        "ids.py",
        "--pcap",
        "pcaps/session.pcap"
    ])


    # 6. Replay
    run([
        "python3",
        "replay.py",
        "--pcap",
        "pcaps/session.pcap"
    ])


    # 7. Generate Report
    run([
        "python3",
        "report.py"
    ])


    print("\nProject Completed Successfully!")


if __name__ == "__main__":
    main()
