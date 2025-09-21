def find_missing_and_repeated(nums):
    for n in nums:
        if nums.count(n)==2:
            repeated=n
            break
    for i in range(1,len(nums)+1):
        if i not in nums:
            missing=i
            break
    print("Repeated :",repeated)
    print("Missing :",missing)
    return repeated+missing

inp=input("Enter a number")
input_=list(map(int,inp.split()))
print("Sum of Repeated and Missing :",find_missing_and_repeated(input_))