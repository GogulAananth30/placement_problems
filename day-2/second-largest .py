def second_num(arr):
    first=second=float('-inf')

    for i in arr:
        if i>first:
            second=first
            first=i
        else:
            if first>i>second:
                second=i
    print(second)
arr=[1,2,3,6,5]
second_num(arr)
