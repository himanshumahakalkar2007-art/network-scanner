#!/usr/bin/env python3
"""
Network Scanner
Educational TCP port scanner for authorized hosts/networks.
"""

import argparse
import ipaddress
import json
import socket
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime


COMMON_PORTS = {
    21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP", 53: "DNS",
    80: "HTTP", 110: "POP3", 139: "NetBIOS", 143: "IMAP",
    443: "HTTPS", 445: "SMB", 3389: "RDP", 8080: "HTTP-Alt"
}


def parse_ports(port_text):
    ports = set()
    for item in port_text.split(","):
        item = item.strip()
        if not item:
            continue
        if "-" in item:
            start, end = map(int, item.split("-", 1))
            if start < 1 or end > 65535 or start > end:
                raise ValueError("Invalid port range.")
            ports.update(range(start, end + 1))
        else:
            port = int(item)
            if not 1 <= port <= 65535:
                raise ValueError("Port must be between 1 and 65535.")
            ports.add(port)
    return sorted(ports)


def scan_port(host, port, timeout):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((host, port))
        if result == 0:
            return {
                "port": port,
                "state": "open",
                "service": COMMON_PORTS.get(port, "unknown")
            }
    except (socket.timeout, OSError):
        pass
    finally:
        sock.close()
    return None


def scan_host(host, ports, timeout, workers):
    results = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [executor.submit(scan_port, host, p, timeout) for p in ports]
        for future in as_completed(futures):
            result = future.result()
            if result:
                results.append(result)
    return sorted(results, key=lambda x: x["port"])


def main():
    parser = argparse.ArgumentParser(
        description="Educational TCP network scanner for authorized testing."
    )
    parser.add_argument("target", help="Authorized IPv4 host, e.g. 192.168.1.10")
    parser.add_argument(
        "-p", "--ports", default="21,22,23,25,53,80,110,139,143,443,445,3389,8080",
        help="Ports/ranges, e.g. 22,80,443 or 1-1024"
    )
    parser.add_argument("-t", "--timeout", type=float, default=0.5)
    parser.add_argument("-w", "--workers", type=int, default=50)
    parser.add_argument("-o", "--output", help="Save results as JSON")

    args = parser.parse_args()

    try:
        ipaddress.ip_address(args.target)
        ports = parse_ports(args.ports)
    except ValueError as exc:
        print(f"[!] Input error: {exc}")
        sys.exit(1)

    if not 0.1 <= args.timeout <= 10:
        print("[!] Timeout must be between 0.1 and 10 seconds.")
        sys.exit(1)

    if not 1 <= args.workers <= 200:
        print("[!] Workers must be between 1 and 200.")
        sys.exit(1)

    try:
        hostname = socket.gethostbyaddr(args.target)[0]
    except (socket.herror, OSError):
        hostname = "unknown"

    start = datetime.now()
    print("=" * 60)
    print("NETWORK SCANNER")
    print("=" * 60)
    print(f"Target   : {args.target}")
    print(f"Hostname : {hostname}")
    print(f"Ports    : {len(ports)}")
    print(f"Started  : {start:%Y-%m-%d %H:%M:%S}")
    print("-" * 60)

    results = scan_host(args.target, ports, args.timeout, args.workers)

    if results:
        for item in results:
            print(f"[OPEN] {item['port']:>5}  {item['service']}")
    else:
        print("[INFO] No open TCP ports found in the selected ports.")

    end = datetime.now()
    print("-" * 60)
    print(f"Completed: {end:%Y-%m-%d %H:%M:%S}")
    print(f"Open ports: {len(results)}")

    report = {
        "target": args.target,
        "hostname": hostname,
        "started": start.isoformat(timespec="seconds"),
        "completed": end.isoformat(timespec="seconds"),
        "ports_scanned": ports,
        "open_ports": results
    }

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            json.dump(report, f, indent=2)
        print(f"Report saved: {args.output}")


if __name__ == "__main__":
    main()
