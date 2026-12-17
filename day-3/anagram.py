a=input("Enter a word:")
b=input("Enter the orther word:")
sorted=sorted(a)==sorted(b)
if sorted:
    print(a,b,"is anagram")
else:
    print(a,b,"is not anagram")