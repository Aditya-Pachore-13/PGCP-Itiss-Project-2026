# PGCP-Itiss-Project-2026

# PGCP-ITISS-Project
# 🛡️ Network Recon-to-Detection Full-Stack Lab
> A Python-based cybersecurity project that demonstrates the complete workflow from **network reconnaissance to intrusion detection** in an isolated laboratory environment.

---

## 📖 Overview

The **Network Recon-to-Detection Full-Stack Lab** is an educational cybersecurity framework developed in Python. It combines custom network reconnaissance tools, packet capture, intrusion detection, DNS tunnelling detection, and automated reporting into a single modular project.

The project is intended for learning how reconnaissance traffic is generated, captured, analyzed, and detected using custom-built tools instead of relying solely on existing security software.

---

## ✨ Features

- 🔍 TCP Connect Port Scanner
- ⚡ TCP SYN Scanner
- 🌐 DNS Reconnaissance
- 📡 DNS Tunnelling Detection
- 📥 Live Packet Capture
- 🔁 PCAP Replay
- 🛡️ Rule-Based Intrusion Detection System (IDS)
- 📊 Shannon Entropy Detection
- 📝 JSON & CSV Alert Logging
- 💾 SQLite Database Storage
- 📄 Automated Detection Report Generation
- ✅ Unit Testing

---

# 📂 Project Structure

```
PGCP-ITISS-Project/
│
├── agent.py                  # Project automation/helper module
├── scanner.py                # Network port scanner
├── capture.py                # Packet capture utility
├── ids.py                    # Intrusion Detection System
├── dns_recon.py              # DNS reconnaissance
├── dns_tunnel.py             # DNS tunnelling module
├── entropy.py                # Shannon entropy detection
├── replay.py                 # Replay captured PCAP files
├── report.py                 # Detection report generator
├── rules.py                  # IDS rule engine
├── database.py               # SQLite database operations
├── check_dns.py              # DNS validation utility
│
├── network.db                # SQLite database
├── test.pcap                 # Sample PCAP
├── test_dns.pcap             # DNS sample capture
│
├── rules/
│   └── rules.conf            # Detection rules
│
├── logs/
│   ├── alerts.json
│   ├── alerts.csv
│   └── report.txt
│
├── tests/
│   ├── test_entropy.py
│   ├── test_rules.py
│   └── test_scanner.py
│
├── grafana-sqlite-datasource/
│
└── README.md
```

---

# 🏗 Workflow

```
            User
              │
              ▼
     Network Scanner
              │
              ▼
      Packet Capture
              │
              ▼
         PCAP Storage
              │
              ▼
 Intrusion Detection System
      │                 │
      ▼                 ▼
 Rule Engine     Entropy Analysis
      │
      ▼
 Alert Generation
      │
      ▼
 JSON / CSV Logs
      │
      ▼
 Detection Report
```

---

# 🛠 Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.x | Core Development |
| Socket Programming | Network Scanning |
| Scapy | Packet Capture & Analysis |
| SQLite | Alert Storage |
| VirtualBox | Lab Environment |
| Git | Version Control |
| VS Code | Development |
| Grafana | Visualization (Optional) |

---

# 🚀 Installation

Clone the repository

```bash
git clone https://github.com/<your-username>/PGCP-ITISS-Project.git
```

Go to the project directory

```bash
cd PGCP-ITISS-Project
```

Install dependencies

```bash
pip install scapy
```

---

# ▶ Usage

### Network Scanner

```bash
python scanner.py
```

### Packet Capture

```bash
sudo python capture.py
```

### DNS Reconnaissance

```bash
python dns_recon.py
```

### DNS Tunnel Detection

```bash
python dns_tunnel.py
```

### Run IDS

```bash
python ids.py
```

### Replay Captured Packets

```bash
python replay.py
```

### Generate Report

```bash
python report.py
```

---

# 📁 Output

The framework produces

- Port Scan Results
- PCAP Files
- IDS Alerts
- JSON Logs
- CSV Logs
- SQLite Database
- Detection Report

---

# 🧪 Testing

Run all tests

```bash
python -m unittest discover tests
```

or

```bash
python tests/test_scanner.py
python tests/test_rules.py
python tests/test_entropy.py
```

---

# 🔒 Safety Notice

⚠️ This project is intended **only for educational and research purposes**.

All experiments should be performed inside an isolated VirtualBox laboratory network.

Do **not** scan or monitor systems without proper authorization.

---

# 🚀 Future Improvements

- Web Dashboard
- Real-time Monitoring
- Machine Learning Detection
- Email Notifications
- Docker Deployment
- SIEM Integration
- Additional Detection Rules
- Multi-threaded Scanning

---

# 👥 Team

- Giridhar ST
- Aditya Pachore
- Durgesh Giri
- Krunal Chandekar
- Kshitij Bhondave

---

# 📜 License

This project was developed as part of the **PG Diploma in IT Infrastructure, Systems & Security (PG-DITISS)** at **C-DAC Bengaluru**.

---

## ⭐ Support

If you found this project useful, consider giving it a ⭐ on GitHub.
