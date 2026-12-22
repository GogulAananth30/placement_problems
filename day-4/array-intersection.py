arr1=list(map(int,input("Enter the first array:").split()))
arr2=list(map(int,input("Enter the first array:").split()))

result=[]
for i in arr1:
    if i in arr2:
        if i not in result:
            result.append(i)
print("Intersection:",result) 
