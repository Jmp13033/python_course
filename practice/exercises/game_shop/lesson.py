"""Read together. Trace one potion through the program."""

# A dictionary connects each item name to a price.
prices = {"potion": 5, "shield": 20, "sword": 30}
for item in prices:
    print(f"{item} costs {prices[item]} gold")

# For this first trip, the shopkeeper offers one specific item.
name = input("What is your hero's name? ")
gold = 20
backpack = []
item = "potion"
price = prices[item]


def can_buy(gold, price):
    return gold >= price


answer = input(f"Buy a {item} for {price} gold? (yes/no) ")
if answer == "yes":
    if can_buy(gold, price):
        gold = gold - price
        backpack.append(item)
        print(f"You bought a {item}!")
    else:
        print("You need more gold.")
else:
    print("Maybe next time.")

print(f"{name} has {gold} gold left.")
print(f"Backpack: {backpack}")
