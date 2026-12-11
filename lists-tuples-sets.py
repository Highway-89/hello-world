#Lists [] = mutable, most flexible
#Tuple () = immutable, faster (can't change element)
#Set {} = mutable (add/remove), unordered,
#         NO duplicates, best for membership testing

#Lists []
#fruits = ["apple", "orange", "banana"]
#print(fruits[0])

#replace
#fruits[2] = "mango"

#add
#fruits.append("durian")

#remove
#fruits.remove("banana")

#similar to remove
#fruits.pop(2)

#delete all
#fruits.clear()

#for fruit in fruits:
#    print(fruit, end=" ")

#Tuple () can't be change. (remove, append, add)
#fruits = ["apple", "orange", "banana"]
#for fruit in fruits:
#    print(fruit, end=" ")

#Set {} can append(add)/remove but can't replace because it's unorder.
fruits = {"apple", "orange", "banana"}
#fruits.add("mango")

#for fruit in fruits:
#    print(fruit, end=" ")

#To use set to test membership
fruit = input("Enter a fruit to search for: ")
if fruit in fruits:
    print(f"{fruit} was found")
else:
    print(f"{fruit} was not found")
