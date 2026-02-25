while True:
    age= int(input("Enter your age: "))
    if age<=110 and age > 0:
        if age >= 65:
            print("You are a senior citizen!")
        elif age < 18:
            print("You are not an adult!")
        elif age >=18:
            print("You are an adult!")


    else:
        print("Enter a valid age!")