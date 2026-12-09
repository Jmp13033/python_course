# PYTHON CLASSES — IN-CLASS PRACTICE SOLUTIONS
# Instructor reference. Exercises 1–16 and bonus battle.


# PART 1: PET
class Pet:
    # 1
    def __init__(self, name, energy=100):
        self.name = name
        self.energy = energy

    # 2
    def show_stats(self):
        print(f"{self.name}: {self.energy} energy")

    # 3
    def play(self):
        self.energy = max(0, self.energy - 10)

    # 4
    def rest(self):
        self.energy = min(100, self.energy + 20)

    # 5
    def is_tired(self):
        return self.energy < 30


# PART 2: BACKPACK
class Backpack:
    # 6
    def __init__(self, owner):
        self.owner = owner
        self.items = []

    # 7
    def add_item(self, item):
        self.items.append(item)

    # 8
    def remove_item(self, item):
        if item in self.items:
            self.items.remove(item)
            return True
        return False

    # 9
    def count_items(self):
        return len(self.items)

    # 10
    def show_items(self):
        for item in self.items:
            print(item)


# PART 3: RPG CHARACTER
class Character:
    # 11
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.max_health = health
        self.attack_power = attack_power

    # 12
    def show_stats(self):
        print(f"{self.name}: {self.health}/{self.max_health} HP")

    # 13
    def take_damage(self, damage):
        self.health = max(0, self.health - damage)

    # 14
    def heal(self, amount):
        if self.is_alive():
            self.health = min(self.max_health, self.health + amount)

    # 15
    def is_alive(self):
        return self.health > 0

    # 16
    def attack(self, target):
        if self.is_alive() and target.is_alive():
            target.take_damage(self.attack_power)


# BONUS: Interactive turn-based battle.
def battle():
    hero = Character("Knight", 100, 25)
    enemy = Character("Goblin", 80, 15)

    while hero.is_alive() and enemy.is_alive():
        hero.show_stats()
        enemy.show_stats()
        choice = input("1. Attack  2. Heal: ")

        if choice == "1":
            hero.attack(enemy)
        elif choice == "2":
            hero.heal(20)
        else:
            print("Invalid choice. Try again.")
            continue

        if enemy.is_alive():
            enemy.attack(hero)

    hero.show_stats()
    enemy.show_stats()
    if hero.is_alive():
        print("You won!")
    else:
        print("The goblin won!")


def run_tests():
    print("--- Pet ---")
    dog = Pet("Buddy")
    cat = Pet("Luna", 25)
    dog.show_stats()               # Buddy: 100 energy
    dog.play()
    dog.show_stats()               # Buddy: 90 energy
    dog.rest()
    dog.show_stats()               # Buddy: 100 energy
    print(cat.is_tired())          # True
    cat.show_stats()               # Luna: 25 energy
    tired_pet = Pet("Max", 5)
    tired_pet.play()
    print(tired_pet.energy)        # 0

    assert dog.energy == 100
    assert cat.energy == 25 and cat.is_tired()
    assert tired_pet.energy == 0

    print("\n--- Backpack ---")
    bag = Backpack("Knight")
    other_bag = Backpack("Wizard")
    bag.add_item("Sword")
    bag.add_item("Potion")
    bag.show_items()
    print(bag.count_items())       # 2
    print(other_bag.count_items()) # 0
    removed = bag.remove_item("Sword")
    print(removed)                 # True
    missing = bag.remove_item("Map")
    print(missing)                 # False
    print(bag.count_items())       # 1

    assert removed and not missing
    assert bag.items == ["Potion"]
    assert other_bag.items == []

    print("\n--- Character ---")
    hero = Character("Knight", 100, 25)
    enemy = Character("Goblin", 80, 10)
    hero.attack(enemy)
    enemy.attack(hero)
    hero.show_stats()              # Knight: 90/100 HP
    enemy.show_stats()             # Goblin: 55/80 HP
    assert hero.health == 90 and enemy.health == 55

    hero.heal(50)
    print(hero.health)             # 100
    enemy.take_damage(100)
    print(enemy.health)            # 0
    print(enemy.is_alive())        # False
    enemy.heal(20)
    print(enemy.health)            # 0
    enemy.attack(hero)
    print(hero.health)             # 100

    assert hero.health == 100
    assert enemy.health == 0 and not enemy.is_alive()
    print("\nAll practice checks passed!")


if __name__ == "__main__":
    run_tests()
    # Uncomment to play the bonus project:
    # battle()
