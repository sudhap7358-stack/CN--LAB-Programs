
import socket

# Create UDP socket
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Enter filename
filename = input("Enter the filename: ")

# Send filename to server
client.sendto(filename.encode(), ('localhost', 12345))

# Receive file contents from server
data, server_address = client.recvfrom(4096)

# Display received contents
print("\nFile Contents:")
print(data.decode())

# Close socket
client.close()
