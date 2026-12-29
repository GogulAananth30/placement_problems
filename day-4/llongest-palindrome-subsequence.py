s = input("Enter a string: ")

rev = s[::-1]

n = len(s)

dp = []

for i in range(n + 1):
    row = []

    for j in range(n + 1):
        row.append(0)

    dp.append(row)

for i in range(1, n + 1):
    for j in range(1, n + 1):

        if s[i - 1] == rev[j - 1]:
            dp[i][j] = 1 + dp[i - 1][j - 1]

        else:
            dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

print("Longest Palindromic Subsequence:", dp[n][n])