num=int(input("Enter the Decimal value:"))
octal=""

while num>0:
    rem=num%8
    octal=str(rem)+octal
    num=num//8
print(octal)