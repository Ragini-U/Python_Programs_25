def is_anagram(str1,str2):
    return sorted(str1.lower())==sorted(str2.lower())

s1=input("Enter first string:")
s2=input("Enter second string:")
if is_anagram(s1,s2):
    print("Strings are anagram")
else:
    print("Strings are not anagram")