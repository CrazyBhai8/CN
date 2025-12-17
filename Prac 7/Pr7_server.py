import socket
from datetime import datetime

HOST = socket.gethostname()
PORT = 5555

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((HOST, PORT))
server_socket.listen(2)

print("SERVER - Waiting for Client...")
client_socket, address = server_socket.accept()
print(f"Client connected from {address}\n")

while True:
    message = client_socket.recv(1024).decode()
    if not message:
        break  # handle disconnection

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] Client: {message}")

    if message.lower() == 'quit':
        print("Connection closed by Client")
        break

    reply = input("Server: ")
    client_socket.send(reply.encode())

    if reply.lower() == 'quit':
        print("Connection closed by Server")
        break

client_socket.close()
server_socket.close()
print("Server closed")
