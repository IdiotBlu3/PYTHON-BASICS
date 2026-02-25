while True:
    number=int(input("Enter a number: "))
    if number >=0 and number.is_integer():

        if number%5==0 and number%2==0:
            print("The number is divisible by 5 and is an even number!")
        else:
            print("Your number isnt an even number! ")
    else:
        print("Enter a positive number!")