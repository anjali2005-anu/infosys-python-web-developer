import socket

# Create socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client.connect(('localhost', 12345))

# Send message
client.send("Hello Server".encode())

# Receive response
data = client.recv(1024)

print("Server:", data.decode())

# Close connection
client.close()