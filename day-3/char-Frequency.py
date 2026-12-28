s=input("Enter the word:")

freq={}

for i in s:
    if i in freq:
        freq[i]=freq[i]+1
    else:
        freq[i]=1
for i in freq:
    print(i,"=",freq[i])




    """

s = input("Enter the word:")
word = s.split()
smallest = word[0]
freq = {}
for i in word:
        freq[i] = len(i)
for i in freq:
    if freq[i] < freq[smallest]:
        smallest = i
print(smallest)

    """