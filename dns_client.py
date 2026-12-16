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
