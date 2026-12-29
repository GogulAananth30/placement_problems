n=int(input("Enter the num ber of rows:"))
a=[]
for i in range(n):
    row=list(map(int,input().split()))
    a.append(row)

for i in range(len(a)):
    a[i]=a[i][::-1]
    
for i in range(len(a)):
    print(a[i])