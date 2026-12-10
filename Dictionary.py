# dictionary = a collection of {key:value} pairs
#             ordered and changeable. No duplicates
Capitals = {"USA" : "Washington D.C.",
          "Japan" : "Tokyo",
          "Germany": "Berlin",
          "Thailand": "Bangkok"}
#fetch data from dictionary called "Capital"
print(Capitals.get("USA"))
#If the key word is not in the dictionary, the output will be None.
print(Capitals.get("China"))
#Update the dictionary
Capitals.update({"Brazil" : "Brazilia"})
#Delete the item in the dictionary
Capitals.pop("Thailand")

for key, value in Capitals.items():
    print(f"{key}:{value}")
