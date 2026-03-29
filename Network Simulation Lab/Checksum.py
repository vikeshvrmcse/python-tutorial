def calculate_checksum(data, word_size):
    for binary in data:
        if len(binary) != word_size:
            raise ValueError("All binary strings must have the same length as the word size.")


    checksum = 0

    for binary in data:
        checksum += int(binary, 2)

    max_value = 2**word_size - 1
    while checksum > max_value:
        checksum = (checksum & max_value) + (checksum >> word_size)

    checksum = ~checksum & max_value

    return format(checksum, f"0{word_size}b")


def verify_checksum(data, word_size, checksum):
    data_with_checksum = data + [checksum]

    new_checksum = calculate_checksum(data_with_checksum, word_size)

    return new_checksum == "0" * word_size


data = [
    "11010011",
    "01101100",
    "10011010",
    "00100111"
]
word_size = 8

checksum = calculate_checksum(data, word_size)
print(f"Checksum: {checksum}")

is_valid = verify_checksum(data, word_size, checksum)
print(f"Checksum valid: {is_valid}")
