# Distributed Log Aggregation System — Team 10

## Overview
This project demonstrates UDP-based collection of application log records, CSV storage, and an OpenFlow 1.3 SDN test network using Mininet and OS-Ken.

## Project structure
- `clients/log_client.py` — sends JSON log records over UDP.
- `server/log_server.py` — receives JSON records on UDP port 5000 and appends them to `results/logs.csv`.
- `controller/controller.py` — OS-Ken OpenFlow 1.3 learning-switch controller for the Mininet network.
- `results/logs.csv` — sample/previously collected log output; new records append when the server runs from the project root.

## Run the UDP demonstration on Windows
Install Python 3 if it is not already installed. Open PowerShell in this folder.

Terminal 1:
```powershell
py -3 server\log_server.py
```

Terminal 2:
```powershell
py -3 clients\log_client.py
```

Enter a client name, for example `host1`. The server should display INFO, WARNING, ERROR, and CRITICAL messages. Stop the server with `Ctrl+C`.

To send to a different server address:
```powershell
py -3 clients\log_client.py 192.168.1.20 5000
```
Replace the example IP with the actual reachable server address.

## Run the SDN demonstration on the Ubuntu VM
The controller and Mininet require the configured Linux environment. From the Ubuntu VM, run the controller in one terminal:

```bash
~/osken-venv/bin/osken-manager --ofp-tcp-listen-port 6633 ~/CN_Team10/controller/controller.py
```

In a second Ubuntu terminal, start Mininet:

```bash
sudo mn --controller=remote,ip=127.0.0.1,port=6633 --switch ovs,protocols=OpenFlow13 --topo single,2
```

At `mininet>` run:
```text
pingall
```

The controller should stay running while Mininet is active. Adjust the project path if the folder is stored somewhere else in the Ubuntu VM.

## Current verified results
- The UDP log server received four messages in a local test using port 9999 and stored them in CSV format.
- The shared starter client/server use JSON over UDP port 5000; run the Windows test above to verify this pair as well.
- The OS-Ken learning-switch controller started and reported one connected switch in the Ubuntu VM.
- Mininet `pingall` completed with 0% packet loss in the two-host topology.

## Limitations / pending work
The controller currently implements ordinary learning-switch forwarding. Severity-aware SDN priority or queueing for CRITICAL logs has **not** been implemented or verified. The local UDP test and Mininet network test are separate demonstrations until they are integrated and tested together. Do not report critical-log prioritization under congestion as completed until that test exists.

## GitHub notes
Commit the source code, README, `.gitignore`, and small sample CSV. Do not commit Python virtual environments, secrets, or generated cache files.
