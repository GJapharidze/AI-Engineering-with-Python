weight = float(input("Enter your weight in kilograms: "))
height =float(input("Enter your height in metres: "))
bmi = weight / height**2

if bmi < 19:
    print("You are underweight")
elif bmi>25:
    print("You are overweight")
else:
    print("You are normalweight")