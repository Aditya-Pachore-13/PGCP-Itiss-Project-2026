import sqlite3
import os

DB_PATH = "/var/lib/grafana/network-recon/network_recon.db"

def connect():

    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS scans(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        target TEXT,
        scanner TEXT,
        port INTEGER,
        status TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS packets(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        src_ip TEXT,
        dst_ip TEXT,
        protocol TEXT,
        length INTEGER
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS dns(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        domain TEXT,
        record_type TEXT,
        value TEXT
    )
    """)

    cur.execute("""
    CREATE TABLE IF NOT EXISTS alerts(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp TEXT,
        attack TEXT,
        severity TEXT,
        source TEXT,
        destination TEXT
    )
    """)

    conn.commit()

    return conn
