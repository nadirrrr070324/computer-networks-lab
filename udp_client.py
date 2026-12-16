import socket
HOST = "127.0.0.1"
PORT = 50415
BUFFER_SIZE = 1024

def main():
    print("UDP Client Started")
    print("=" * 40)
    print("Name: NADIIR HUSSAIN")
    print("Roll No: 25MVCSER0415")
    print("=" * 40)

    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as client_socket:
        while True:
            try:
                message = input("Enter message (exit to quit): ")
            except (EOFError, KeyboardInterrupt):
                print()
                break
            if message.lower() == "exit":
                break
            client_socket.sendto(message.encode("utf-8"), (HOST, PORT))
            response, _server_address = client_socket.recvfrom(BUFFER_SIZE)
            print("Server Response:", response.decode("utf-8", errors="replace"))

if __name__ == "__main__":
    main()
