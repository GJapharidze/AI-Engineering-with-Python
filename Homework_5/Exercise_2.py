import random


num = random.randint(1, 99)
tries =5

while tries>0:
    print("Tries left:", tries)
    guessed = int(input("Guess the random number 1 through 100: "))

    if guessed<1 or guessed>99:
        print("number must be between 1 and 100!")
        continue

    if guessed<num:
        print("number is higher than that")
    elif guessed>num:
        print("number is lower than that")
    else:
        print("YOU WON!!!")
        break;
    tries-=1
else:
    print("You lost")
    print("Secret number was", num)
    