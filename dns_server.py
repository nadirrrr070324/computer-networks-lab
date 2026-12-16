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
