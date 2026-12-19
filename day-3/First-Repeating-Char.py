s = input("Enter a string: ")

for i in range(len(s)):

    if s[i] in s[i+1:]:
        print("First repeating character:", s[i])
        break

else:
    print("No repeating character")