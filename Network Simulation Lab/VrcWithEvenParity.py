def vrc_even(data):
    if not data:
        return "0"*8

    vrc_data=[]
    for binary in data:
        count_ones=binary.count('1')
        parity_bit=1 if count_ones%2==1 else 0
        vrc_data.append(binary+str(parity_bit))
    return vrc_data

data = [
    "11010011",
    "01101100",
    "10011010"
]

vrc_even_data = vrc_even(data)
print("VRC (even parity):")
for row in vrc_even_data:
    print(row)