
# CRC-CCITT (16-bit) Error Detection

def crc_ccitt(data):
    generator = "10001000000100001"  # CRC-CCITT polynomial
    data = data + "0" * 16

    data = list(data)

    for i in range(len(data) - 16):
        if data[i] == '1':
            for j in range(17):
                data[i + j] = str(
                    int(data[i + j]) ^ int(generator[j])
                )

    remainder = ''.join(data[-16:])
    return remainder


# Sender side
data = input("Enter the data bits: ")

crc = crc_ccitt(data)

print("CRC bits:", crc)

transmitted_data = data + crc

print("Transmitted data:", transmitted_data)


# Receiver side
received_data = input("\nEnter received data: ")

remainder = crc_ccitt(received_data)

print("Remainder:", remainder)

if remainder == "0000000000000000":
    print("No error detected.")
else:
    print("Error detected!")
