
import socket

# Create UDP socket
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind server to IP address and port
server.bind(('localhost', 12345))

print("Server is waiting for requests...")

while True:
    # Receive filename from client
    filename, client_address = server.recvfrom(1024)
    filename = filename.decode()

    print("Requested file:", filename)

    try:
        # Open and read the requested file
        with open(filename, 'r') as file:
            data = file.read()

        # Send file contents to client
        server.sendto(data.encode(), client_address)
        print("File sent successfully.")

    except FileNotFoundError:
        # Send error message if file does not exist
        server.sendto("File not found!".encode(), client_address)
        print("File not found.")
