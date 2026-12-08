# Computer Networks Laboratory Manual

This repository contains the complete laboratory manual for Computer Networks experiments 1-4, along with all the Python program files needed to execute the experiments.

## 📁 Contents

- **Computer Networks Lab Manual.md** - Complete laboratory manual with detailed instructions for all 4 experiments
- **dns_server.py** - DNS Server program (Experiment 2)
- **dns_client.py** - DNS Client program (Experiment 2)
- **udp_server.py** - UDP Server program (Experiment 3)
- **udp_client.py** - UDP Client program (Experiment 3)
- **tcp_server.py** - TCP File Server program (Experiment 4)
- **tcp_client.py** - TCP File Client program (Experiment 4)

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
- Develop connectionless UDP socket application
- Simulate real-time communication (like online gaming)
- Message exchange between client and server

### Experiment 4: TCP File Transfer Application
- Develop reliable TCP-based file transfer
- Transfer files between client and server
- Verify received files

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

#### Experiment 3: UDP Client-Server
1. Open two Command Prompt windows
2. In the first window, run: `python udp_server.py`
3. In the second window, run: `python udp_client.py`
4. Enter messages to exchange with the server

#### Experiment 4: TCP File Transfer
1. Open two Command Prompt windows
2. In the first window, run: `python tcp_server.py`
3. In the second window, run: `python tcp_client.py`
4. Enter the file path when prompted
5. Check the `received_files` folder for the transferred file

## 📝 Notes

- For single-computer testing, use `127.0.0.1` (localhost)
- For two-computer testing, change the `SERVER_HOST` in client programs to the server's IPv4 address
- Ensure Python is installed and added to PATH
- Make sure no firewall is blocking the specified ports

## 📚 License

This laboratory manual is for educational purposes.

## 👨‍💻 Author

Created for Computer Networks Laboratory Course
