num = int(input("Enter a number: "))

ones = ["zero", "one", "two", "three", "four", "five",
        "six", "seven", "eight", "nine"]

tens = ["", "", "twenty", "thirty", "forty", "fifty",
        "sixty", "seventy", "eighty", "ninety"]

special = ["ten", "eleven", "twelve", "thirteen", "fourteen",
           "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
if num<10:
    print(ones[num])
elif num<20:
    print(special[num-10])
elif num<100:
    print(tens[num//10],ones[num%10])
else:
    h=num//100
    r=num%100

    print(ones[h],"hundred",end="")

    if 0<r<10:
        print(ones[r])
    elif 10<=r<20:
        print(special[r-1])
    elif r>=20:
        print(tens[r//10],ones[r%10])