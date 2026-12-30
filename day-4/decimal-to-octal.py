num=int(input("Enter the Decimal value:"))
octal=""

while num>0:
    rem=num%8
    octal=str(rem)+octal
    num=num//8
print(octal)


"""
n = int(input().strip())
print(oct(n))        # e.g., 0o12 for 10
print(format(n, "o"))  # e.g., 12 for 10

"""