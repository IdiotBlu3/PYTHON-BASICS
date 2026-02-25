import random
while True:
    guess=input("Enter a number: ")
    guess=int(guess)

    if guess <=10:
        randomNumber=random.randint(0,10)
        print(randomNumber)

        if guess==randomNumber:
            print("You got it right!")
        else:
            print("try again!")
    else:
        print("Enter a number thats smaller than 10!")