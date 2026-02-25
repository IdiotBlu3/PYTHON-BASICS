
while True:
    score=int(input("Enter a grade: "))

    if score>0 and score<=100:
        if score >= 90:
            print("Grade: A!")
        elif score >= 80:
            print("Grade: B!")
        elif score >=70:
            print("Grade: C!")
        elif score >=60:
            print("Grade: D!")
        elif score >= 50:
            print("Grade: E")
        
        else:
            print("You fail!")
    else:
        print("Enter a valid Grade!")