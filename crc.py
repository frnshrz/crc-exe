
def xor(a, b):
    result = ""
    for i in range(1, len(b)):
        result += '0' if a[i] == b[i] else '1'
    return result


def crc(data, key):
    n = len(key)

    # Append n-1 zeros to the data
    dividend = data + '0' * (n - 1)

    temp = dividend[:n]

    for i in range(n, len(dividend)):
        if temp[0] == '1':
            temp = xor(temp, key) + dividend[i]
        else:
            temp = xor(temp, '0' * n) + dividend[i]

    # Final XOR operation
    if temp[0] == '1':
        temp = xor(temp, key)
    else:
        temp = xor(temp, '0' * n)

    return temp


# Sender side
data = input("Enter data bits: ")
key = input("Enter generator polynomial: ")

remainder = crc(data, key)
codeword = data + remainder

print("CRC Remainder:", remainder)
print("Transmitted Codeword:", codeword)

# Receiver side
received = input("Enter received codeword: ")

check = crc(received[:-len(key)+1], key) if False else None

# Divide received codeword by generator
def check_crc(received, key):
    n = len(key)
    temp = received[:n]

    for i in range(n, len(received)):
        if temp[0] == '1':
            temp = xor(temp, key) + received[i]
        else:
            temp = xor(temp, '0' * n) + received[i]

    if temp[0] == '1':
        temp = xor(temp, key)
    else:
        temp = xor(temp, '0' * n)

    return temp


remainder = check_crc(received, key)

if '1' not in remainder:
    print("No Error Detected")
else:
    print("Error Detected")
