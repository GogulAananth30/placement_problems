n = int(input("Enter the number of rows: "))

a = []

for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

symmetric=True
for i in range(len(a)):
    for j in range(len(a)):
        if a[i][j]!=a[j][i]:
            symmetric=False
if symmetric:
    print("Symmetric Matrix")

else:
    print("Not a Symmetric Matrix")

