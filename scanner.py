#!/usr/bin/env python3

import socket
import argparse
from datetime import datetime
from database import connect

parser = argparse.ArgumentParser()

parser.add_argument("--target", required=True)
parser.add_argument("--start", type=int, default=1)
parser.add_argument("--end", type=int, default=1024)

args = parser.parse_args()

conn = connect()
cur = conn.cursor()

print(f"Scanning {args.target}...")

for port in range(args.start, args.end + 1):

    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(0.5)

    result = s.connect_ex((args.target, port))

    if result == 0:

        print(f"[OPEN] Port {port}")

        cur.execute("""
        INSERT INTO scans
        (timestamp,target,scanner,port,status)
        VALUES (?,?,?,?,?)
        """, (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            args.target,
            "TCP Connect",
            port,
            "OPEN"
        ))

    s.close()

conn.commit()
conn.close()

print("Scan Complete")
