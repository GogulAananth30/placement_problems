s = input("Enter a string: ")

result = ""

for i in s:

    if i != " ":
        result = result + i

print("After removing spaces:", result)