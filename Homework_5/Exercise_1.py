num = int(input("Enter your number (non-negative): "))

factorial = 1
for i in range(1, num+1):
    factorial*=i

print(f"factorial of {num} is {factorial}")