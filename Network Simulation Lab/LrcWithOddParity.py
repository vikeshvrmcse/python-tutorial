def odd_lrc(data):
    if not data:
        return "0"*8
    length=len(data[0])
    for binary in data:
        if len(binary)!=length:
            raise ValueError("All data must be equal length.")
    lrc=[0]*length
    for binary in data:
        for i, bit in enumerate(binary):
            lrc[i]^=int(bit)
    lrc=[bit^1 for bit in lrc]
    return ''.join(str(bit) for bit in lrc)

data=[
    "11010011",  
    "01101100",
    "10011010"
    ]
lrc = odd_lrc(data)
print(f"Calculated lrc using odd parity: {lrc}")
