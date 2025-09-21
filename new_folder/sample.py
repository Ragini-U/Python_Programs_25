def print_formatted(number):
    # your code goes here
    bin_num = bin(number)[2:]
    bin_str = str(bin_num)
    l = len(bin_str)
    for i in range(1, number + 1):
        oct_i = oct(i)[2:]
        hex_i = hex(i)[2:]
        bin_i = bin(i)[2:]
        print(str(i).rjust(l), str(oct_i).rjust(l), str(hex_i).upper().rjust(l), str(bin_i).rjust(l))


n = int(input())
print_formatted(n)