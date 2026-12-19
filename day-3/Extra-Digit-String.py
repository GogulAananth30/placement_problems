s = input("Enter a string: ")

result = ""

for i in s:

    if i.isdigit():
        result = result + i

print("Extracted digits:", result)