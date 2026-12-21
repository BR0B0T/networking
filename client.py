import socket


HOST = "127.0.0.1"
PORT = 5000


with socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
) as client_socket:

    client_socket.connect((HOST, PORT))

    print(f"Connected to {HOST}:{PORT}")
    print(f"Local endpoint: {client_socket.getsockname()}")

    while True:
        message = input("Enter message (or quit): ")

        if message.lower() == "quit":
            break
        if not message:
            continue

        client_socket.sendall(message.encode())
        response = client_socket.recv(1024)

        if not response:
            print("Server disconnected")
            break

        print(f"Server response: {response.decode()}")

print("Client disconnected")