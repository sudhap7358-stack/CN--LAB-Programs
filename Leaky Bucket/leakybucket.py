
# Leaky Bucket Algorithm

bucket_size = int(input("Enter bucket capacity: "))
output_rate = int(input("Enter output rate: "))
n = int(input("Enter number of packets: "))

bucket = 0

for i in range(n):
    packet_size = int(input(f"Enter packet {i+1} size: "))

    print("\nPacket size:", packet_size)

    if bucket + packet_size <= bucket_size:
        bucket += packet_size
        print("Packet added to bucket.")
    else:
        print("Bucket overflow! Packet discarded.")

    print("Current bucket content:", bucket)

    # Leaking packets at a constant rate
    if bucket >= output_rate:
        bucket -= output_rate
        print("Packets sent:", output_rate)
    else:
        print("Packets sent:", bucket)
        bucket = 0

    print("Remaining bucket content:", bucket)

print("\nTransmission completed.")
