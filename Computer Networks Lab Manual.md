# COMPUTER NETWORKS
# LABORATORY MANUAL

## EXPERIMENTS 1 TO 2

---

## EXPERIMENT 1

### Identify standard network hardware components such as NICs, switches, routers, and cables, and use network configuration and diagnostic commands to troubleshoot connectivity issues in a small office network.

### Identification of Network Hardware and Network Troubleshooting

**Aim:** To identify standard network hardware components such as NICs, switches, routers and cables, and to use network configuration and diagnostic commands to troubleshoot connectivity issues in a small office network.

### Objectives
- Identify the functions of a Network Interface Card (NIC), switch, router and Ethernet cable.
- View the IP configuration of a Windows computer.
- Use basic network configuration and diagnostic commands.
- Test connectivity and identify common network problems.

### Hardware and Software Requirements

#### Figure 1. Common network hardware components

| Component | Purpose |
|------------|---------|
| NIC (Network Interface Card) | Provides a computer with a wired or wireless network interface. |
| Network switch | Connects multiple devices within the same Local Area Network (LAN). |
| Router | Connects different networks and commonly provides access to the Internet. |
| Ethernet cable (Cat5e/Cat6) | Carries data between computers, switches and routers. |
| Computer with Windows 10/11 | Used to inspect hardware and execute commands. |
| Command Prompt (CMD) | Used to run network configuration and diagnostic commands. |

### Important Commands and Their Uses

| Command | Purpose |
|---------|---------|
| `ipconfig` | Displays basic IP configuration. |
| `ipconfig /all` | Displays detailed adapter configuration, MAC address, DHCP and DNS information. |
| `ping 127.0.0.1` | Tests the local TCP/IP stack. |
| `ping 192.168.1.1` | Tests connectivity to the default gateway. |
| `ping 8.8.8.8` | Tests reachability to an external IP address. |
| `nslookup google.com` | Tests DNS name resolution. |
| `tracert google.com` | Displays the route to a destination. |
| `getmac` | Displays MAC addresses of network interfaces. |

---

## EXPERIMENT 2

### Develop a DNS-based client-server application that accepts domain name queries, resolves them to IP addresses, and returns the results to clients using socket communication.

### DNS-Based Client–Server Application Using Socket Programming

**Aim:** To develop a DNS-based client-server application that accepts domain name queries, resolves them to IP addresses, and returns the results to clients using socket communication.

### Learning Objectives
- Understand DNS and its role in translating domain names into IP addresses.
- Understand client-server communication using TCP sockets.
- Create a server that accepts domain-name queries and resolves them.
- Create a client that sends a query and displays the server's response.

### Program 1 – DNS Server

Create a file named `dns_server.py` and type the following program:

```python
import socket

# Create a TCP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 50415

# Bind socket to address
server_socket.bind((HOST, PORT))

# Listen for client connections
server_socket.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")
print("=" * 40)
print("Name: NADIIR HUSSAIN")
print("Roll No: 25MVCSER0415")
print("=" * 40)

while True:
    # Accept client connection
    client_socket, address = server_socket.accept()
    print("Connected to:", address)

    try:
        # Receive domain name from client
        domain = client_socket.recv(1024).decode().strip()
        print("Received domain:", domain)

        # Resolve domain name into IPv4 addresses
        ip_addresses = socket.gethostbyname_ex(domain)[2]

        if ip_addresses:
            response = "IP Address(es): " + ", ".join(ip_addresses)
        else:
            response = "No IP address found."

    except socket.gaierror:
        response = "Error: Domain name could not be resolved."
    except UnicodeDecodeError:
        response = "Error: Invalid query received."

    # Send result to client
    client_socket.sendall(response.encode())
    print("Response sent:", response)

    # Close this client connection
    client_socket.close()
```

### Program 2 – DNS Client

Create a second file named `dns_client.py` and type the following program:

```python
import socket

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 50415

# Create a TCP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

try:
    # Connect to DNS server
    client_socket.connect((HOST, PORT))

    # Accept domain name from user
    domain = input("Enter domain name: ").strip()

    # Send domain name to server
    client_socket.sendall(domain.encode())

    # Receive IP address from server
    response = client_socket.recv(4096).decode()

    # Display result
    print("\nDNS Resolution Result:")
    print(response)
    print("=" * 40)
    print("Name: NADIIR HUSSAIN")
    print("Roll No: 25MVCSER0415")
    print("=" * 40)

except ConnectionRefusedError:
    print("Error: DNS server is not running.")
except OSError as error:
    print("Network error:", error)
finally:
    # Close connection
    client_socket.close()
```

### Execution Procedure on Windows

1. Create a folder on the Desktop named `ComputerNetworksLab`.
2. Save the server program as `dns_server.py` and the client program as `dns_client.py` in that folder. Ensure that the files do not have an extra `.txt` extension.
3. Open the first Command Prompt window and change to the folder. For example: `cd %USERPROFILE%\Desktop\ComputerNetworksLab`
4. Start the server by executing: `python dns_server.py`
5. Keep the server window open. It should display that the DNS server is running and waiting for a client.
6. Open a second Command Prompt window and change to the same folder.
7. Start the client by executing: `python dns_client.py`.
8. When prompted, enter a domain name such as `www.google.com`.
9. Observe the IP address or error displayed by the client. Check the server window for the received query and response.
10. Run the client again with other domain names and record the results.

### Sample Execution and Output

**Server window (sample):**
```
DNS Server is running...
Waiting for client connection...
========================================
Name: NADIIR HUSSAIN
Roll No: 25MVCSER0415
========================================
Connected to: ('127.0.0.1', 54321)
Received domain: www.google.com
Response sent: IP Address(es): <resolved IPv4 address>
```

**Client window (sample):**
```
Enter domain name: www.google.com

DNS Resolution Result:
IP Address(es): <resolved IPv4 address>
========================================
Name: NADIIR HUSSAIN
Roll No: 25MVCSER0415
========================================
```

The actual IP address can differ depending on DNS responses, location and time. The sample above uses a placeholder rather than a fixed address.

---

## END OF LABORATORY MANUAL
