n = int(input("Enter the size: "))

a = []

for i in range(n):
    row = list(map(int, input().split()))
    a.append(row)

found = False

for i in range(n):
    min_val = min(a[i])
    j = a[i].index(min_val)

    max_val = max(a[k][j] for k in range(n))

    if min_val == max_val:
        print("Saddle Point:", min_val)
        found = True

if not found:
    print("No Saddle Point")