def analyse_sentences(sentence):
    words=sentence.split()
    result={}

    for i in words:
        if i not in result:
            result[i]={
                "length":len(i),
                "is_palindrome":i==i[::-1],
                "count":words.count(i)
            }
    return result

sentence=input("Enter a sentence")
analysis=analyse_sentences(sentence)
for i,info in analysis.items():
    print(i, info)
