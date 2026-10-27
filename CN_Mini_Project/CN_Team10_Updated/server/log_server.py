"""Receive JSON log records over UDP and append them to results/logs.csv."""
import csv
import json
import os
import socket
from datetime import datetime

HOST = "0.0.0.0"
PORT = 5000
CSV_PATH = os.path.join("results", "logs.csv")

os.makedirs(os.path.dirname(CSV_PATH), exist_ok=True)
file_exists_and_has_data = os.path.exists(CSV_PATH) and os.path.getsize(CSV_PATH) > 0

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))
print(f"UDP Log Server listening on {HOST}:{PORT}")
print(f"Appending received records to {CSV_PATH}")

try:
    with open(CSV_PATH, "a", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        if not file_exists_and_has_data:
            writer.writerow(["Receive_Time", "Client", "Sequence", "Severity", "Message"])
            file.flush()

        while True:
            data, address = server.recvfrom(4096)
            receive_time = datetime.now().isoformat(timespec="milliseconds")
            try:
                log = json.loads(data.decode("utf-8"))
                client = str(log.get("client", "unknown"))
                sequence = log.get("sequence", -1)
                severity = str(log.get("severity", "INFO")).upper()
                message = str(log.get("message", ""))

                writer.writerow([receive_time, client, sequence, severity, message])
                file.flush()
                print(f"[{receive_time}] [{severity}] [{client}@{address[0]}] {message}")
            except (ValueError, UnicodeDecodeError, AttributeError):
                print(f"Invalid JSON log received from {address[0]}:{address[1]}")
except KeyboardInterrupt:
    print("\nUDP Log Server stopped.")
finally:
    server.close()
