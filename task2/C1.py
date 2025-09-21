def is_automorphic(num):
    sq = num **2
    num_str=str(num)
    sq_str=str(sq)
    if sq_str.endswith(num_str):
        return True
    else:
        return False


num = int(input("Enter a number:"))
if is_automorphic(num):
    print(num, "is automorphic")
else:
    print(num, "is not automorphic")