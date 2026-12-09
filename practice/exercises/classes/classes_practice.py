# PYTHON CLASSES — IN-CLASS PRACTICE
# Replace pass with your own code. Uncomment each test after its
# matching method is ready. Run the file often and compare the outputs.
# Assume starting health and attack power are positive integers, and
# damage and healing amounts are nonnegative integers.


# PART 1: CREATE YOUR FIRST CLASS
class Pet:
    # 1. Store the pet's name and energy (default energy is 100).
    def __init__(self, name, energy=100):
        pass

    # 2. Print "<name>: <energy> energy".
    def show_stats(self):
        pass

    # 3. Decrease energy by 10, but never let it go below 0.
    def play(self):
        pass

    # 4. Increase energy by 20, but never let it exceed 100.
    def rest(self):
        pass

    # 5. Return True if energy is below 30, otherwise False.
    def is_tired(self):
        pass


# PART 2: STORE A LIST IN AN OBJECT
class Backpack:
    # 6. Store the owner's name and create a new empty items list.
    def __init__(self, owner):
        pass

    # 7. Add an item to the list.
    def add_item(self, item):
        pass

    # 8. Remove an item if it exists. Return True if removed,
    # otherwise return False.
    def remove_item(self, item):
        pass

    # 9. Return the number of items.
    def count_items(self):
        pass

    # 10. Print each item on a separate line using a loop.
    def show_items(self):
        pass


# PART 3: MINI PROJECT — RPG CHARACTER
class Character:
    # 11. Store name, health, attack_power, and max_health.
    # max_health should be equal to the starting health.
    def __init__(self, name, health, attack_power):
        pass

    # 12. Print "<name>: <health>/<max_health> HP".
    def show_stats(self):
        pass

    # 13. Subtract damage from health, keeping health at least 0.
    def take_damage(self, damage):
        pass

    # 14. Add amount to health, without exceeding max_health.
    # Do not heal a character whose health is 0.
    def heal(self, amount):
        pass

    # 15. Return True if health is greater than 0.
    def is_alive(self):
        pass

    # 16. If both characters are alive, damage the target using
    # this character's attack_power. Reuse is_alive() and take_damage().
    def attack(self, target):
        pass


# TESTS: uncomment one group at a time as you finish the methods.
if __name__ == "__main__":
    # Pet tests
    # dog = Pet("Buddy")
    # cat = Pet("Luna", 25)
    # dog.show_stats()               # Buddy: 100 energy
    # dog.play()
    # dog.show_stats()               # Buddy: 90 energy
    # dog.rest()
    # dog.show_stats()               # Buddy: 100 energy
    # print(cat.is_tired())          # True
    # cat.show_stats()               # Luna: 25 energy
    # tired_pet = Pet("Max", 5)
    # tired_pet.play()
    # print(tired_pet.energy)        # 0

    # Backpack tests
    # bag = Backpack("Knight")
    # other_bag = Backpack("Wizard")
    # bag.add_item("Sword")
    # bag.add_item("Potion")
    # bag.show_items()               # Sword, then Potion on separate lines
    # print(bag.count_items())       # 2
    # print(other_bag.count_items()) # 0
    # print(bag.remove_item("Sword")) # True
    # print(bag.remove_item("Map"))   # False
    # print(bag.count_items())        # 1

    # Character tests
    # hero = Character("Knight", 100, 25)
    # enemy = Character("Goblin", 80, 10)
    # hero.attack(enemy)
    # enemy.attack(hero)
    # hero.show_stats()              # Knight: 90/100 HP
    # enemy.show_stats()             # Goblin: 55/80 HP
    # hero.heal(50)
    # print(hero.health)             # 100
    # enemy.take_damage(100)
    # print(enemy.health)            # 0
    # print(enemy.is_alive())        # False
    # enemy.heal(20)
    # print(enemy.health)            # 0
    # enemy.attack(hero)
    # print(hero.health)             # 100

    pass


# BONUS CHALLENGE: Build an interactive turn-based battle.
# Create two characters and let the player choose attack or heal.
# The enemy attacks after each valid player turn if it is still alive.
# Stop when one character reaches 0 health. Display the winner.
# Use only the concepts you have already learned.
