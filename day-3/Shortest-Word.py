s = input("Enter a sentence: ")

words = s.split()

shortest = words[0]

for i in words:

    if len(i) < len(shortest):
        shortest = i

print("Shortest word:", shortest)
print("Length:", len(shortest))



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