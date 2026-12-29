n = int(input("Enter size: "))

a = []

for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

for i in range(n):

    if i % 2 == 0:
        for j in range(n):
            print(a[i][j], end=" ")

    else:
        for j in range(n-1, -1, -1):
            print(a[i][j], end=" ")