import socket
HOST = "127.0.0.1"
PORT = 50415
BUFFER_SIZE = 1024

def main():
    # Create a UDP socket and bind it to the server address.
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as server_socket:
        server_socket.bind((HOST, PORT))
        print(f"UDP Server is running on {HOST}:{PORT}...", flush=True)
        print("Waiting for client messages...", flush=True)
        print("=" * 40)
        print("Name: NADIIR HUSSAIN")
        print("Roll No: 25MVCSER0415")
        print("=" * 40)

        while True:
            message, client_address = server_socket.recvfrom(BUFFER_SIZE)
            print("Client:", message.decode("utf-8", errors="replace"), flush=True)
            print("Client Address:", client_address, flush=True)

            response = "Message received by UDP Server"
            server_socket.sendto(response.encode("utf-8"), client_address)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nUDP Server stopped.")
