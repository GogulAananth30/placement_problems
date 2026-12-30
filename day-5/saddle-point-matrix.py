matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

found = False

for i in range(len(matrix)):

    min_value = min(matrix[i])

    for j in range(len(matrix[i])):

        if matrix[i][j] == min_value:

            max_value = matrix[0][j]

            for k in range(len(matrix)):

                if matrix[k][j] > max_value:
                    max_value = matrix[k][j]

            if min_value == max_value:
                print("Saddle Point:", min_value)
                found = True

if found == False:
    print("No Saddle Point")