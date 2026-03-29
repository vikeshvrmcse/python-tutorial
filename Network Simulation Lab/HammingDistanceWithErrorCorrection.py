def hamming_error_correction(received_data):
    n = len(received_data)
    r = 0
    while (2 ** r) <= n:
        r += 1
    
    error_position = 0
    for i in range(r):
        parity_check = 0
        for j in range(1, n + 1):
            if j & (2 ** i) != 0:
                parity_check ^= int(received_data[-j])
        error_position += (parity_check * (2 ** i))
    
    if error_position == 0:
        print("No errors detected.")
        return received_data
    else:
        print(f"Error detected at position: {error_position}")
        # Correct the error
        error_index = n - error_position
        corrected_data = list(received_data)
        corrected_data[error_index] = '0' if received_data[error_index] == '1' else '1'
        corrected_data = ''.join(corrected_data)
        return corrected_data

received_data = "1101011"  
corrected_data = hamming_error_correction(received_data)

print("Original Received Data:", received_data)
print("Corrected Data:", corrected_data)
