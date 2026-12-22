s=input("Enter the String:")
result=[]

for ch in s:
    if 'A' <= ch <= 'Z':
        result.append(chr(ord(ch)+32))
    elif 'a' <= ch <= 'z':
        result.append(chr(ord(ch)-32))
    else:
        result=[]
print("".join(result))