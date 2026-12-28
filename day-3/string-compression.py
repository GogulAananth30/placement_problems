s = input("Enter a string: ")

freq = {}

for i in s:
    if i in freq:
        freq[i] = freq[i] + 1
    else:
        freq[i] = 1

for i in freq:
    print(i + str(freq[i]), end="")