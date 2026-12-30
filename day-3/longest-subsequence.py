arr=[3,10,2,1,20]
dp=[1]*len(arr)

for i in range(len(arr)):
    for j in range(i):
        if arr[i]>arr[j]:
            dp[i]=max(dp[i],dp[j]+1)

print(max(dp))
print((dp))
