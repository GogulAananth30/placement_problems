def lar_smal(arr):
    largest=float('-inf')
    smallest=float('inf')
    
    for i in arr:
        if i>largest:
            largest=i
    for i in arr:
        if i<smallest:
            smallest=i
    return smallest,largest
arr=[1,2,3,4,5]
print(lar_smal(arr))
