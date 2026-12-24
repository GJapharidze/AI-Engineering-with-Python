bill = 50

while (bill > 0):
    print("Current bill is", bill)
    cash = int(input("place your banknote: "))
    if cash != 5 and cash!=10 and cash != 20:
        print("your banknote is invalid, it must be either 5, 10 or 20")
    else:
        bill-=cash

print("Your change is", -bill)