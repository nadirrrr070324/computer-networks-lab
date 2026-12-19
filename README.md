# Computer Networks Laboratory Manual

This repository contains the laboratory manual and Python programs for Computer Networks experiments.

## 📁 Contents

- **Computer Networks Lab Manual.md** - Laboratory manual with detailed instructions for experiments 1-4
- **dns_server.py** - DNS Server program (Experiment 2)
- **dns_client.py** - DNS Client program (Experiment 2)
- **udp_server.py** - UDP Server program (Experiment 3)
- **udp_client.py** - UDP Client program (Experiment 3)

## 🧪 Experiments Overview

### Experiment 1: Network Hardware Identification & Troubleshooting
- Identify NICs, switches, routers, and cables
- Use network diagnostic commands (ipconfig, ping, nslookup, tracert, getmac)
- Troubleshoot connectivity issues

### Experiment 2: DNS-Based Client-Server Application
- Develop TCP socket-based DNS resolver
- Server resolves domain names to IP addresses
- Client sends queries and displays results

### Experiment 3: UDP Client-Server Application
- Exchange messages using connectionless UDP datagrams.
- The server listens on `127.0.0.1:12345` and replies to each client message.
- The client sends messages until you enter `exit`.

### Experiment 4: TCP-Based File Transfer Application
- Transfer text or files reliably between a client and server using TCP sockets.
- Server listens on port 5001 and saves received files in the `received_files` folder.
- Client sends file metadata and data in blocks, then displays the server's confirmation.

## 🚀 How to Use

### Prerequisites
- Python 3.x installed
- Windows 10/11 (for Experiment 1)
- Basic understanding of networking concepts

### Running the Programs

#### Experiment 2: DNS Client-Server
1. Open two Command Prompt windows
2. In the first window, run: `python dns_server.py`
3. In the second window, run: `python dns_client.py`
4. Enter a domain name when prompted

## 📝 Notes

- For single-computer testing, use `127.0.0.1` (localhost)
- For two-computer testing, change the `SERVER_HOST` in client programs to the server's IPv4 address
- Ensure Python is installed and added to PATH
- Make sure no firewall is blocking the specified ports

## 📚 License

This laboratory manual is for educational purposes.

## 👨‍💻 Author

Created for Computer Networks Laboratory Course

### Running Experiment 3 and Experiment 4

**Experiment 3 (UDP):** Open two Command Prompt windows in the repository folder. Run `python udp_server.py` in the first, then `python udp_client.py` in the second. Enter messages in the client and use `exit` to close it. Stop the server with `Ctrl+C`.

**Experiment 4 (TCP File Transfer):** Open two Command Prompt windows in the repository folder. Run `python tcp_server.py` in the first, then `python tcp_client.py` in the second. Enter the full path of the file to send when prompted. The received file is saved in `received_files`.
