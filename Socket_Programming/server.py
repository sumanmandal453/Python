import socket
import csv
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


# Create TCP server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "0.0.0.0"
port = 5000

server.bind((host, port))
server.listen(1)

print("Server started successfully.")
print("Waiting for client connection...")

# Accept client connection
conn, addr = server.accept()

print("Client connected:", addr)

# Send welcome message
conn.sendall(b"Hii, I am server\n")

# Receive CSV file size
file_size = struct.unpack("!Q", receive_data(conn, 8))[0]

# Receive CSV file
csv_data = receive_data(conn, file_size)

with open("received_data.csv", "wb") as file:
    file.write(csv_data)

print("CSV file received successfully.")

# Process received CSV file
names = []
marks = []

with open("received_data.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        names.append(row["Name"])
        marks.append(int(row["Marks"]))

# Calculate student marks statistics
total_students = len(marks)
total_marks = sum(marks)
average_marks = total_marks / total_students
highest_marks = max(marks)
lowest_marks = min(marks)

topper = names[marks.index(highest_marks)]

# Generate result text file
with open("result.txt", "w") as file:
    file.write("STUDENT MARKS ANALYSIS REPORT\n")
    file.write("=" * 35 + "\n")

    file.write(f"Total Students: {total_students}\n")
    file.write(f"Total Marks: {total_marks}\n")
    file.write(f"Average Marks: {average_marks:.2f}\n")
    file.write(f"Highest Marks: {highest_marks}\n")
    file.write(f"Lowest Marks: {lowest_marks}\n")
    file.write(f"Topper: {topper}\n")

print("CSV data processed successfully.")
print("Result text file generated.")

# Read result text file
with open("result.txt", "rb") as file:
    result_data = file.read()

# Send text file size and content
conn.sendall(struct.pack("!Q", len(result_data)))
conn.sendall(result_data)

print("Text file sent to client successfully.")

# Close connection
conn.close()
server.close()

print("Server connection closed.")