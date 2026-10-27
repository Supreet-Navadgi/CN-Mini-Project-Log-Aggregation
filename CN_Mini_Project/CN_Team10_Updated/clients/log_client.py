"""Send sample application logs to the UDP aggregation server.

Usage:
    python clients/log_client.py
    python clients/log_client.py 127.0.0.1 5000
    python clients/log_client.py 10.0.0.2 5000   # example Mininet server IP
"""
import json
import socket
import sys
import time
from datetime import datetime

SERVER_IP = sys.argv[1] if len(sys.argv) > 1 else "127.0.0.1"
SERVER_PORT = int(sys.argv[2]) if len(sys.argv) > 2 else 5000
client_name = input("Enter client name: ").strip() or "host1"

logs = [
    ("INFO", "Application started"),
    ("WARNING", "Memory usage is high"),
    ("ERROR", "Database connection failed"),
    ("CRITICAL", "Server failure detected"),
]

with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
    for sequence, (severity, message) in enumerate(logs, start=1):
        log = {
            "client": client_name,
            "sequence": sequence,
            "timestamp": datetime.now().isoformat(timespec="milliseconds"),
            "severity": severity,
            "message": message,
        }
        sock.sendto(json.dumps(log).encode("utf-8"), (SERVER_IP, SERVER_PORT))
        print(f"Sent {severity} to {SERVER_IP}:{SERVER_PORT}: {message}")
        time.sleep(0.5)

print("All logs sent.")
