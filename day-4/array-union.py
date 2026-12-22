arr1=list(map(int,input("enter the first array:").split()))
arr2=list(map(int,input("enter the first array:").split()))

result=[]
for i in arr1:
    if i not in result:
        result.append(i)
for i in arr2:
    if i not in result:
        result.append(i)
result.sort()
print("Union",result)

