arr=[1,2,3,4,4,5,5]
seen=[]
duplicate=[]
for i in arr:
    if i not in seen:
        seen.append(i)
    else:
        duplicate.append(i)

print(seen)

print(duplicate)