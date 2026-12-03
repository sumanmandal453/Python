import socket
import struct


# Function to receive exact number of bytes
def receive_data(conn, size):
    data = b""

    while len(data) < size:
        packet = conn.recv(size - len(data))

        if not packet:
            raise ConnectionError("Connection closed")

        data += packet

    return data


# Create TCP client socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Enter the server machine's IP address
host = input("Enter server IP address: ")
port = 5000

# Connect to server
client.connect((host, port))

print("Connected to server successfully.")

# Receive welcome message
message = b""

while not message.endswith(b"\n"):
    message += receive_data(client, 1)

print("Server:", message.decode().strip())

# Read CSV file
with open("data.csv", "rb") as file:
    csv_data = file.read()

# Send CSV file size and content
client.sendall(struct.pack("!Q", len(csv_data)))
client.sendall(csv_data)

print("CSV file sent to server successfully.")

# Receive text file size
file_size = struct.unpack("!Q", receive_data(client, 8))[0]

# Receive text file content
result_data = receive_data(client, file_size)

# Save received text file
with open("received_result.txt", "wb") as file:
    file.write(result_data)

print("Text file received from server successfully.")

# Display received result
print("\nRECEIVED REPORT")
print(result_data.decode())

# Close client connection
client.close()

print("Client connection closed.")