
import socket

HOST = "127.0.0.1"
PORT = 65432

# Create a TCP socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to IP address and port
server.bind((HOST, PORT))

# Listen for client connections
server.listen(1)

print("Server started...")
print("Waiting for client connection...")

# Accept client connection
conn, addr = server.accept()

print("Client connected:", addr)

# Send the first message to the client
conn.sendall("Hii, I am Server\n".encode())

reader = conn.makefile("r", encoding="utf-8")

while True:

    # Receive message from client
    data = reader.readline()

    if not data:
        break

    message = data.rstrip("\n")

    print("Client:", message)

    if message.lower() == "exit":
        break

    # Send response to client
    response = input("Server: ")

    conn.sendall((response + "\n").encode())

    if response.lower() == "exit":
        break

# Close the connection
reader.close()
conn.close()
server.close()

print("Connection closed.")
