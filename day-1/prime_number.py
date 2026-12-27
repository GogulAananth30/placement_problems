num = int(input("Enter the number: "))

if num <= 1:
    num_prime = False
else:
    num_prime = True
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:          
            num_prime = False    
            break                 

if num_prime:
    print(num, "is prime")
else:
    print(num, "is not prime")
 