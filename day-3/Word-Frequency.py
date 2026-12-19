s=input("Enter the word:")
word=s.split()
freq={}

for i in word:
    if i in freq:
        freq[i]=freq[i]+1
    else:
        freq[i]=1
for i in freq:
    print(i,"=",freq[i])