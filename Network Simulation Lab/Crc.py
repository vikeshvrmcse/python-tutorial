def calculate_crc(data, generator):

    data_extended = data + '0' * (len(generator) - 1)
    data_extended = list(data_extended)
    generator = list(generator)

    for i in range(len(data)):
        if data_extended[i] == '1':
            for j in range(len(generator)):
                data_extended[i + j] = str(int(data_extended[i + j]) ^ int(generator[j]))

    remainder = ''.join(data_extended[-(len(generator) - 1):])
    return remainder


def append_crc(data, generator):
    remainder = calculate_crc(data, generator)
    return data + remainder


data = "11010011101100"  
generator = "1011"

crc_remainder = calculate_crc(data, generator)
print(f"CRC Remainder: {crc_remainder}")

data_with_crc = append_crc(data, generator)
print(f"Data with CRC: {data_with_crc}")
