n=int(input("Enter number of row:"))
a=[]

for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)

for i in range(len(a)):
    a[i].sort()  #a[i]=sorted(a[i])

print("sorted elements:")
for row in a:
    print(*row)

    