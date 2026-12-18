import random

x = random.randint(1, 10)
user_input = int(input("Please guess your number from 1 - 10: "))

while True:
    if user_input > x:
        user_input = int(input("Your number is higher, please guess again: "))
    elif user_input < x:
        user_input = int(input("Your number is lower, please guess again: "))
    else:
        print("Correct!")
        break
