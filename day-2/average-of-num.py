def avg(arr):
    count=sum=0
    for i in arr:
        count+=1
        sum+=i
    average=sum/count
    print(average)
    
arr=[1,2,3,4,5]
avg(arr)