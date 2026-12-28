s=input("Enter the word:")

freq={}

for i in s:
    if i in freq:
        freq[i]=freq[i]+1
    else:
        freq[i]=1
for i in freq:
    if freq[i]>1:
        print("element:",i)
        break