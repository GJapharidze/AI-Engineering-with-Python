firstNum = float(input("Enter first number: "))
secondNum = float(input("Enter second number: "))
operator = input("Enter the operator: ")

if operator == "+":
    print(firstNum + secondNum)
elif operator == "-":
    print(firstNum - secondNum)
elif operator == "*":
    print(firstNum*secondNum)
elif operator == "/":
    if secondNum == 0:
        print("Cannot divide by zero")
    else:
        print(firstNum / secondNum)
else:
    print("invalid operator")