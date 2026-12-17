text=input("Enter a string:")

while True:

    print("\n----String operation----")
    print("1.Upper case")
    print("2.Lower caase")
    print("3.Lenght")
    print("4.Reverce")
    print("5.Exit")

    choice=int(input("Enter your choice:"))


    match choice:
        case 1:
            print(text.upper())
        case 2:
            print(text.lower())
        case 3:
            print(len(text))
        case 4:
            print(text[::-1])
        case 5:
            print("Thank You")
            break

