arr = [16, 17, 4, 3, 5, 2]

for i in range(len(arr)):

    leader = True

    for j in range(i + 1, len(arr)):

        if arr[i] <= arr[j]:
            leader = False
            break

    if leader == True:
        print(arr[i], end=" ")