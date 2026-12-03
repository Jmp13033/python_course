# PYTHON FUNCTIONS — HOMEWORK
# Complete each function by replacing pass with your own code.
# Use parameters, return values, conditionals, loops, lists and dictionaries.
# Do not change the test calls. No imports or classes are needed.

# PART 1: Independent functions

# 1. Return the area of a rectangle.
def rectangle_area(width, height):
    pass

# 2. Return the number of vowels in a word (a, e, i, o, u).
# Count uppercase vowels too. Hint: use lower().
def count_vowels(word):
    pass

# 3. Return a list containing only positive numbers (greater than zero).
def positive_numbers(numbers):
    pass

# 4. Return the largest number in a nonempty list using a loop.
# Do not use max(). Return None for an empty list.
def find_largest(numbers):
    pass

# 5. Return the final price after applying a percentage discount.
# Example: apply_discount(100, 20) -> 80.0
# The default discount is 10 percent.
def apply_discount(price, percent=10):
    pass

# PART 2: MINI PROJECT — GAME SHOP
# Each item is a dictionary containing a name, price and quantity.
# Build functions that work together to manage a player's shopping cart.

# 6. Return a new dictionary containing the item's information.
def create_item(name, price, quantity):
    pass

# 7. Return the cost of one cart item (price multiplied by quantity).
def item_cost(item):
    pass

# 8. Return the total cost of all items in the cart.
# Reuse item_cost() inside a for loop. An empty cart costs 0.
def cart_total(cart):
    pass

# 9. Return the total number of individual items in the cart.
# Example: 2 potions and 1 sword -> 3
# Do not just return the length of the cart.
def count_items(cart):
    pass

# 10. Return True if the player has enough gold to buy the cart.
# Reuse cart_total().
def can_afford(cart, gold):
    pass

# 11. Return the player's remaining gold after purchasing the cart.
# If the player cannot afford it, return their original gold.
# Reuse can_afford() and cart_total().
def checkout(cart, gold):
    pass

# 12. Print a receipt showing each item's name, quantity and cost,
# followed by the total cost. Reuse item_cost() and cart_total().
def print_receipt(cart):
    pass

# BONUS: Build an interactive menu using a while loop:
# 1. Add an item (ask for name, price, quantity)
# 2. View receipt
# 3. Checkout (ask for available gold; display remaining gold or error)
# 4. Quit
# Create a new function called shop_menu() for this challenge.
# Reject negative prices and quantities of zero or less.
# Call shop_menu() only after completing it.


if __name__ == "__main__":
    print(rectangle_area(5, 4))                       # 20
    print(count_vowels("Adventure"))                  # 4
    print(positive_numbers([-3, 0, 5, -1, 8]))       # [5, 8]
    print(find_largest([-8, -2, -5]))                # -2
    print(find_largest([]))                           # None
    print(apply_discount(100, 20))                   # 80.0
    print(apply_discount(100))                       # 90.0

    # Complete create_item() before testing the remaining shop functions.
    potion = create_item("Potion", 15, 2)
    sword = create_item("Sword", 50, 1)
    print(potion)  # {"name": "Potion", "price": 15, "quantity": 2}

    # Remove this guard once create_item() works.
    if potion is not None and sword is not None:
        cart = [potion, sword]
        print(item_cost(potion))                     # 30
        print(cart_total(cart))                       # 80
        print(count_items(cart))                     # 3
        print(can_afford(cart, 100))                 # True
        print(can_afford(cart, 50))                  # False
        print(checkout(cart, 100))                    # 20
        print(checkout(cart, 50))                     # 50
        print_receipt(cart)
        # Expected receipt (format can vary):
        # Potion x2: 30 gold
        # Sword x1: 50 gold
        # Total: 80 gold
