# 🔎 Network Scanner

A lightweight Python TCP network scanner for **authorized security testing and cybersecurity education**.

## 📌 Project Overview

The Network Scanner checks selected TCP ports on an IPv4 host and reports ports that accept a TCP connection. It is designed as a beginner-friendly cybersecurity project demonstrating socket programming, TCP/IP concepts, concurrency, command-line interfaces, and JSON reporting.

## ✨ Features

- TCP connect scanning
- Custom ports and port ranges
- Multithreaded scanning
- Configurable connection timeout
- Common-service identification
- JSON report export
- Clean command-line output
- Input validation

## 🛠️ Technologies

- Python 3
- Python `socket`
- `concurrent.futures`
- `argparse`
- JSON
- Git & GitHub

## 📁 Project Structure

```text
network-scanner/
├── network_scanner.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── screenshots/
│   └── README.md
└── docs/
    └── PROJECT_REPORT.md
```

## ⚙️ Installation

### Windows

Install Python 3 from the official Python website, then verify:

```powershell
python --version
```

Clone the repository:

```powershell
git clone https://github.com/YOUR_USERNAME/network-scanner.git
cd network-scanner
```

No third-party packages are required.

### Linux / Kali

```bash
python3 --version
git clone https://github.com/YOUR_USERNAME/network-scanner.git
cd network-scanner
```

## 🚀 Usage

Scan common ports:

```bash
python network_scanner.py 192.168.1.1
```

Scan selected ports:

```bash
python network_scanner.py 192.168.1.1 -p 22,80,443
```

Scan a range:

```bash
python network_scanner.py 192.168.1.1 -p 1-1024
```

Save a JSON report:

```bash
python network_scanner.py 192.168.1.1 -p 22,80,443 -o scan_report.json
```

Adjust timeout and worker count:

```bash
python network_scanner.py 192.168.1.1 -p 1-1000 -t 0.5 -w 50
```

## 🧪 Example Output

```text
============================================================
NETWORK SCANNER
============================================================
Target   : 192.168.1.1
Hostname : router.local
Ports    : 13
Started  : 2026-08-10 15:00:00
------------------------------------------------------------
[OPEN]    22  SSH
[OPEN]    53  DNS
[OPEN]    80  HTTP
[OPEN]   443  HTTPS
------------------------------------------------------------
Completed: 2026-08-10 15:00:02
Open ports: 4
```

## 📊 What the Project Demonstrates

| Area | Demonstration |
|---|---|
| Networking | TCP/IP and ports |
| Python | Functions, exceptions, CLI |
| Security | Authorized port enumeration |
| Concurrency | ThreadPoolExecutor |
| Reporting | JSON export |
| DevOps | Git/GitHub project structure |

## 🔐 Ethical Use

Only scan systems and networks that you own or have explicit permission to test. Do not use this project to bypass access controls, evade detection, or scan third-party systems without authorization.

## 🔮 Future Improvements

- CIDR host discovery
- Banner grabbing
- Service/version detection
- CSV reporting
- HTML reports
- Basic GUI
- Async scanning
- Configurable service database
- Unit tests
- CI workflow

## 👨‍💻 Portfolio Description

**Network Scanner | Python, Networking, Cybersecurity**

Developed a multithreaded TCP network scanner in Python that checks configurable ports, identifies common services, validates input, and exports scan results to JSON. The project demonstrates practical TCP/IP networking, socket programming, concurrency, and cybersecurity fundamentals.

## 📄 Project Report

See [`docs/PROJECT_REPORT.md`](docs/PROJECT_REPORT.md) for the objective, methodology, testing, results, limitations, and conclusion.
