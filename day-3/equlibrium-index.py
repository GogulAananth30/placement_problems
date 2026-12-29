arr=[1,3,5,2,2]
for i in range(len(arr)):
    left=0
    right=0

    for j in range(i):
        left=left+arr[j]

    for j in range(i+1,len(arr)):
        right=right+arr[j]

    if left==right:
        print("Equlibrium triangle")
        break
else:
    print("NOt Equlibrium triangle")