def product_list(mylist):
    prod=1
    for i in mylist:
        prod*=i
    return prod

mylist=[2,4,3,7,8]
print("Product of elements in list=",product_list(mylist))