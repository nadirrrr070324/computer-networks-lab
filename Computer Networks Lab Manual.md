# COMPUTER NETWORKS
# LABORATORY MANUAL

**NADIR HUSSAIN**

**ROLL NO - 25MVCSER0415**

## EXPERIMENTS 1 TO 4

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

## EXPERIMENT 3

### Develop a connectionless client-server application using UDP sockets to exchange messages between clients and servers, simulating applications such as online gaming or real-time communication.

### UDP-Based Client–Server Application Using Socket Programming

**Aim:** To develop a connectionless client-server application using UDP sockets to exchange messages between clients and servers, simulating applications such as online gaming or real-time communication.

### Learning Outcomes
- Understand connectionless communication using UDP.
- Create UDP client and server sockets using Python.
- Use `bind()`, `sendto()`, `recvfrom()` and `close()` methods.
- Exchange messages between a client and a server without establishing a connection.

### Server Algorithm
1. Start the server program.
2. Create a UDP socket using `AF_INET` and `SOCK_DGRAM`.
3. Bind the socket to the IP address `127.0.0.1` and port number `12345`.
4. Wait for a datagram from a client using `recvfrom()`.
5. Decode and display the received message and client address.
6. Prepare a response message and send it to the client using `sendto()`.
7. Repeat the receive-and-reply process.

### Client Algorithm
1. Start the client program and create a UDP socket.
2. Specify the server address and port number.
3. Read a message from the user.
4. If the message is `exit`, stop the loop.
5. Encode and send the message using `sendto()`.
6. Receive the server's response using `recvfrom()` and display it.
7. Repeat until the user enters `exit`, then close the socket.

### Program 1 – UDP Server Program

Create a file named `udp_server.py` and type the following program:

```python
import socket

# Create UDP socket
server_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Server IP address and port
server_address = ('127.0.0.1', 12345)

# Bind socket to the address
server_socket.bind(server_address)

print("UDP Server is running...")
print("Waiting for client messages...")

while True:
    # Receive message and client address
    message, client_address = server_socket.recvfrom(1024)

    print("Client:", message.decode())
    print("Client Address:", client_address)

    # Prepare and send response
    response = "Message received by UDP Server"
    server_socket.sendto(response.encode(), client_address)
```

### Program 2 – UDP Client Program

Create a second file named `udp_client.py` and type the following program:

```python
import socket

# Create UDP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

# Server address
server_address = ('127.0.0.1', 12345)

print("UDP Client Started")

while True:
    message = input("Enter message (exit to quit): ")

    if message.lower() == "exit":
        break

    # Send message to server
    client_socket.sendto(message.encode(), server_address)

    # Receive server response
    response, server = client_socket.recvfrom(1024)
    print("Server Response:", response.decode())

client_socket.close()
```

### Explanation of Important Socket Functions

| Function / Term | Purpose |
|-----------------|---------|
| `socket.socket()` | Creates a new socket. |
| `AF_INET` | Specifies IPv4 addressing. |
| `SOCK_DGRAM` | Specifies datagram communication, which is used by UDP. |
| `bind()` | Associates the server socket with a local IP address and port. |
| `sendto()` | Sends a datagram to a specified destination address. |
| `recvfrom()` | Receives a datagram and returns the sender's address. |
| `encode()` / `decode()` | Converts between strings and bytes. |
| `close()` | Closes the socket. |

### Procedure to Execute the Experiment in Windows
1. Save the server program as `udp_server.py`.
2. Save the client program as `udp_client.py`.
3. Open Command Prompt and navigate to the folder using: `cd Desktop\UDP_Experiment`
4. In the first Command Prompt window, execute: `python udp_server.py`
5. Open a second Command Prompt window, navigate to the same folder and execute: `python udp_client.py`
6. Enter a message such as `Hello Server` in the client window.
7. Observe the received message in the server window and the reply in the client window.
8. Enter `exit` in the client window to terminate the client.

### Sample Output

**Server Window:**
```
UDP Server is running...
Waiting for client messages...
Client: Hello Server
Client Address: ('127.0.0.1', 54321)
Client: Player 1 moved to position 10, 20
Client Address: ('127.0.0.1', 54321)
```

**Client Window:**
```
UDP Client Started
Enter message (exit to quit): Hello Server
Server Response: Message received by UDP Server
Enter message (exit to quit): Player 1 moved to position 10, 20
Server Response: Message received by UDP Server
Enter message (exit to quit): exit
```

---

## EXPERIMENT 4

### Develop a TCP-based client-server application to transfer text or files reliably between two systems, simulating file sharing within an organization.

### TCP-Based File Transfer Using Socket Programming

**Aim:** To develop a TCP-based client-server application to transfer text or files reliably between two systems, simulating file sharing within an organization.

### Learning Outcomes
- Understand connection-oriented communication using TCP.
- Create TCP client and server sockets using Python.
- Use `bind()`, `listen()`, `accept()`, `connect()`, `sendall()` and `recv()` methods.
- Transfer a file from a client computer to a server computer and verify the received file.

### Server Algorithm
1. Create a TCP socket using `AF_INET` and `SOCK_STREAM`.
2. Bind the socket to the server IP address and port number 5001.
3. Call `listen()` to wait for client connection requests.
4. Accept a client connection using `accept()`.
5. Receive the filename length, filename and file size.
6. Receive the file data in blocks until the specified number of bytes is received.
7. Save the received data in the `received_files` folder.
8. Send a success message to the client and close the client connection.
9. Continue listening for another client.

### Client Algorithm
1. Create a TCP socket.
2. Specify the server IP address and port number.
3. Connect to the server using `connect()`.
4. Ask the user to enter the path of the file to transfer.
5. Send the filename length, filename and file size.
6. Read the file in blocks and transmit each block using `sendall()`.
7. Receive and display the server's confirmation message.
8. Close the socket.

### Program 1 – TCP Server Program

Create a file named `tcp_server.py` and type the following program:

```python
import socket
import os
import struct

HOST = "0.0.0.0"   # Listen on all network interfaces
PORT = 5001
SAVE_DIR = "received_files"

os.makedirs(SAVE_DIR, exist_ok=True)

def receive_exact(conn, size):
    """Receive exactly size bytes or raise an error if connection ends."""
    data = bytearray()
    while len(data) < size:
        chunk = conn.recv(min(4096, size - len(data)))
        if not chunk:
            raise ConnectionError("Client disconnected before transfer completed")
        data.extend(chunk)
    return bytes(data)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(5)

print(f"TCP File Server listening on port {PORT}...")

try:
    while True:
        conn, address = server.accept()
        print("Connected by:", address)

        try:
            with conn:
                # Read 2-byte filename length
                name_length = struct.unpack("!H", receive_exact(conn, 2))[0]
                if name_length == 0:
                    raise ValueError("Invalid filename")

                filename = receive_exact(conn, name_length).decode("utf-8")
                filename = os.path.basename(filename)  # Prevent path traversal

                # Read 8-byte file size
                file_size = struct.unpack("!Q", receive_exact(conn, 8))[0]

                save_path = os.path.join(SAVE_DIR, filename)
                remaining = file_size

                with open(save_path, "wb") as file:
                    while remaining > 0:
                        chunk = conn.recv(min(4096, remaining))
                        if not chunk:
                            raise ConnectionError("Incomplete file received")
                        file.write(chunk)
                        remaining -= len(chunk)

                print(f"Received {filename} ({file_size} bytes)")
                conn.sendall(b"File received successfully")
        except Exception as error:
            print("Transfer error:", error)

except KeyboardInterrupt:
    print("\nServer stopped.")
finally:
    server.close()
```

### Program 2 – TCP Client Program

Create a second file named `tcp_client.py` and type the following program:

```python
import socket
import os
import struct

SERVER_HOST = "127.0.0.1"  # Change to server computer's IPv4 address
SERVER_PORT = 5001

file_path = input("Enter the full path of the file to send: ").strip().strip('"')

if not os.path.isfile(file_path):
    print("File not found.")
    raise SystemExit

filename = os.path.basename(file_path)
name_bytes = filename.encode("utf-8")

if len(name_bytes) > 65535:
    print("Filename is too long.")
    raise SystemExit

file_size = os.path.getsize(file_path)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((SERVER_HOST, SERVER_PORT))
    print("Connected to TCP server.")

    # Send filename length, filename and file size
    client.sendall(struct.pack("!H", len(name_bytes)))
    client.sendall(name_bytes)
    client.sendall(struct.pack("!Q", file_size))

    # Send file contents in blocks
    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(4096)
            if not chunk:
                break
            client.sendall(chunk)

    # Receive server confirmation
    response = client.recv(1024).decode("utf-8")
    print("Server:", response)

print("File transfer completed.")
```

### Explanation of Important Socket Functions

| Function / Term | Purpose |
|-----------------|---------|
| `SOCK_STREAM` | Creates a TCP stream socket. |
| `bind()` | Associates the server socket with an IP address and port. |
| `listen()` | Places the server socket in listening mode. |
| `accept()` | Accepts an incoming client connection. |
| `connect()` | Establishes a connection to the server. |
| `sendall()` | Sends all supplied bytes, continuing until sent or an error occurs. |
| `recv()` | Receives a portion of the byte stream. |
| `struct.pack()` / `unpack()` | Encodes and decodes fixed-size numeric fields in the transfer header. |
| `close()` | Closes the socket. |

### Procedure to Execute in Windows
1. Copy the server code into `tcp_server.py` and save it.
2. Copy the client code into `tcp_client.py` and save it.
3. For testing on one computer, keep `SERVER_HOST` as `127.0.0.1` in the client program.
4. Open Command Prompt, navigate to the folder and run: `python tcp_server.py`
5. Open a second Command Prompt window, navigate to the same folder and run: `python tcp_client.py`
6. When prompted, enter the full path of a file, for example: `C:\Users\Student\Desktop\sample.txt`
7. Check the server terminal for the received filename and size.
8. Open the `received_files` folder. The transferred file should be present.
9. For two-computer testing, change `SERVER_HOST` in the client program to the server computer's IPv4 address and run the server and client on their respective computers.

### Sample Output

**Server Window:**
```
TCP File Server listening on port 5001...
Connected by: ('127.0.0.1', 54321)
Received sample.txt (1250 bytes)
```

**Client Window:**
```
Enter the full path of the file to send: sample.txt
Connected to TCP server.
Server: File received successfully
File transfer completed.
```

---

## END OF LABORATORY MANUAL
