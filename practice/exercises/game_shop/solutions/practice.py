"""One trip to the game shop. Completed example."""

prices = {"potion": 5, "shield": 20, "sword": 30}


# This part is ready. The same three variables from lesson.py now
# belong to a player. For example, player.gold starts at 20.
class Player:
    def __init__(self, name):
        self.name = name
        self.gold = 20
        self.backpack = []


def show_shop(prices):
    print("Welcome to the game shop!")
    # 1. Loop over prices. Print each item and its price.
    # Hint: Look at the first loop in lesson.py.
    for item in prices:
        print(f"{item} costs {prices[item]} gold")


def can_buy(gold, price):
    # 2. Return True if gold is greater than or equal to price.
    # Hint: A comparison already gives you True or False.
    return gold >= price


def buy_item(player, item, price):
    # 3. Subtract price from player.gold.
    # Then append item to player.backpack.
    player.gold -= price
    player.backpack.append(item)


# The shopkeeper handles the questions and receipt for you.
if __name__ == "__main__":
    player = Player(input("Hero name > "))
    show_shop(prices)
    choice = input("What would you like to buy? ").strip().lower()

    if choice not in prices:
        print("We don't sell that item.")
    elif can_buy(player.gold, prices[choice]):
        print(f"You can afford the {choice}!")
        buy_item(player, choice, prices[choice])
    else:
        print("You need more gold.")

    print(f"{player.name} has {player.gold} gold left.")
    print(f"Backpack: {player.backpack}")
