def abbreviate(phrase):
    ignore_words={"and","the","of"}
    words=phrase.split()
    abb="".join(w[0].upper() for w in words
                if w.lower() not in ignore_words)
    return abb

str1=input("Enter the phrase:")
print(abbreviate(str1))