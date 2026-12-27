arr = [1, 0, -1, 0, -2, 2]
target = 3

result = []

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        for k in range(j + 1, len(arr)):
            for l in range(k + 1, len(arr)):

                total = arr[i] + arr[j] + arr[k] + arr[l]

                if total == target:
                    temp = sorted([arr[i], arr[j], arr[k], arr[l]])

                    if temp not in result:
                        result.append(temp)

print(result)