binary=input("Enter the binary number:")

decimal=0
power=0

for i in binary[::-1]:
    decimal=decimal+int(i)*(2**power)
    power+=1
print("Decimal number:",decimal)



"""
binary = input().strip()
decimal = int(binary, 2)
print(decimal)

"""