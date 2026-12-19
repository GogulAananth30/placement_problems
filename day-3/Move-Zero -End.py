a=[1,2,0,0,3]
result=[]
count=0
for i in a:
    if i!=0:
        result.append(i)
    else:
        count+=1
for i in range (count) :
    result.append(0)
print(result)
    
