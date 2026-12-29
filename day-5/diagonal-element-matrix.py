n=int(input("Enter the number of rows:"))
a=[]
for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)

print("diagonal elements:")
for i in range(len(a)):
    print(a[i][i],end=" ")