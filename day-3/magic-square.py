n = 3

magic = []

for i in range(n):
    row = []
    for j in range(n):
        row.append(0)
    magic.append(row)

num = 1
i = 0
j = n // 2

while num <= n * n:

    magic[i][j] = num
    num = num + 1

    new_i = (i - 1) % n
    new_j = (j + 1) % n

    if magic[new_i][new_j] != 0:
        i = i + 1
    else:
        i = new_i
        j = new_j

for i in range(n):
    for j in range(n):
        print(magic[i][j], end=" ")
    print()