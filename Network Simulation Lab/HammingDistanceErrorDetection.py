def hamming_error_detection(recieved_data):
    n=len(recieved_data)
    r=0
    while (2**r)<=n:
        r+=1
    error_position=0
    for i in range(r):
        parity_check=0
        for j in range(1,n+1):
            if j&(2**i)!=0:
                parity_check^=int(recieved_data[-j])
        error_position+=(parity_check*(2**i))
    if error_position!=0:
        print(f"Error detected at position: {error_position}")
        error_index=n-error_position
        corrected_data=list(recieved_data)
        corrected_data[error_index] = '0' if recieved_data[error_index]=='1' else "1"
        corrected_data=''.join(corrected_data)
        return corrected_data
    else:
        print(f"No error detected")
        return recieved_data

received_data = "1101011"
corrected_data = hamming_error_detection(received_data)

print("Corrected Data:", corrected_data)
        
    