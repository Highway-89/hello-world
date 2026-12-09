#Shopping Cart
#Set value
cabbage = 3
pork = 5
chicken = 5.5
tax = 0.07
total = 0

#Print the item list
print("-----Item and price list-----")
print("cabbage 3$, pork 5$, chicken 5.5$")

#While True to add item
while True:
    user_input = input("What item do you want to buy? (N to quit): ").lower()
    if user_input == "n":
        break

    elif user_input == "cabbage":
        total = cabbage + total
    elif user_input == "pork":
        total = pork + total
    elif user_input == "chicken":
        total = chicken + total
    else:
        print("We don't have goods, please choose item from the list")
#Calculate total
total = (total * tax) + total

print(f"Your total price is ${total}")
