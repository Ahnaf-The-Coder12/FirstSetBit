num = int(input("Enter number: "))

if num == 0:
    print("No set bits")
else:
    rightmost_set_bit = num & -num
    position = rightmost_set_bit.bit_length()
    print("Position of the first set bit:", position)