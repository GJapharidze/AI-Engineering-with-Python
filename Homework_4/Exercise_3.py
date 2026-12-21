first_num = float(input("Enter first number: "))
second_num = float(input("Enter second number: "))
third_num = float(input("Enter third number: "))

if first_num == second_num or first_num == third_num or second_num == third_num:
    print("You must enter different numbers!")
else:
    if first_num > second_num and first_num > third_num:
        print("Biggest number is", first_num)
    elif second_num>first_num and second_num>third_num:
        print("Biggest number is", second_num)
    else:
        print("Biggest number is", third_num)    