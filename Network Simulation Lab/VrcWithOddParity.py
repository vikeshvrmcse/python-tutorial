def vrc_odd(data):
    if not data:
        return "0"*8
    vrc_data=[]
    for binary in data:
        count_ones=binary.count("0")
        parity_bit=0 if count_ones%2==1 else 1
        vrc_data.append(binary+str(parity_bit))
    return vrc_data

data = [
    "11010011", 
    "01101100",
    "10011010"
]

vrc_odd_data = vrc_odd(data)
print("VRC (odd parity):")
for row in vrc_odd_data:
    print(row)