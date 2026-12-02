
import socket

HOST = "127.0.0.1"
PORT = 65432

# Create a TCP socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to the server
client.connect((HOST, PORT))

print("Connected to Server.")

reader = client.makefile("r", encoding="utf-8")

# Receive the first message from server
print("Server:", reader.readline().rstrip("\n"))

while True:

    # Send message to server
    message = input("Client: ")

    client.sendall((message + "\n").encode())

    if message.lower() == "exit":
        break

    # Receive response from server
    data = reader.readline()

    if not data:
        break

    response = data.rstrip("\n")

    print("Server:", response)

    if response.lower() == "exit":
        break

# Close the connection
reader.close()
client.close()

print("Connection closed.")
