import socket
from datetime import datetime

HOST = socket.gethostname()
PORT = 5555

client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client_socket.connect((HOST, PORT))

print("CLIENT - Connected to Server\n")

while True:
    message = input("Client: ")
    client_socket.send(message.encode())

    if message.lower() == 'quit':
        print("Connection closed by Client")
        break

    reply = client_socket.recv(1024).decode()
    if not reply:
        break  # handle disconnection

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] Server: {reply}")

    if reply.lower() == 'quit':
        print("Connection closed by Server")
        break

client_socket.close()
print("Client closed")
