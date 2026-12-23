arr=list((input("Enter a number:").split()))
k=int(input("Enter rotation:"))

result=arr[k:]+arr[:k]
print(result)
print(" ".join(result))