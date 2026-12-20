import random
#import built-in module random to make it random number.

count = 0
#Create variable name count and set it to 0, waiting to increase after each guess.
x = random.randint(1, 10)
#Creat a variable name x to store a range the number should be random in, using random.randint as built-in syntax.

while True:
    try:
        user_input = int(input("Please guess your number from 1 - 10: "))
    except ValueError:
        print("Please type only number")
        continue
#

    if not (1<= user_input <= 10):
        print("Please guess a number only from 1 - 10")
        continue

    count += 1

    if user_input > x:
        print("Your number is higher, please guess again")
    elif user_input < x:
        print("Your number is lower, please guess again")
    else:
        print("Correct!")
        break
print(f"You guesses {count} {"time" if count == 1 else "times"}")
