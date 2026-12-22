import random
#import built-in random module to generate a random number.

count = 0
#Create a variable named count initialized to 0 to track guesses.
x = random.randint(1, 10)
#Creat a variable name x to store an integer in range the number should be random in, using random.randint as built-in syntax.

while True:
    try:
        user_input = int(input("Please guess your number from 1 - 10: "))
    except ValueError:
        print("Please type only number")
        continue
#try except is a guardrail to prevent crash
    
    if not (1<= user_input <= 10):
        print("Please guess a number only from 1 - 10")
        continue
#Reject out-of-range numbers using if not.

    count += 1
#increament count for each valid user's guess.
#Note that it's +=, not =+. If it's the latter it's only +1 and does not accumulate.

    if user_input > x:
        print("Your number is higher, please guess again")
    elif user_input < x:
        print("Your number is lower, please guess again")
    else:
        print("Correct!")
            break
#Set if else condition and break to break out of the while loop or else the code will always ask the user to guess even after
#the correct answer
print(f"You guesses {count} {"time" if count == 1 else "times"}")
#Display how many guesses it tool with singular/phural grammar.
