# Python Classes and Objects

## 1. Why use classes?

You already know how to use dictionaries to store information and functions to perform tasks. A class lets us put related information and behavior together.

For example, a game player has a name, health, and level. A player can also heal, take damage, and level up.

Without a class:

```python
player = {"name": "Knight", "health": 100}

def show_player(player):
    print(f"{player['name']}: {player['health']} HP")

show_player(player)
```

A class is a blueprint for creating objects. An object (also called an instance) is one individual thing created from that blueprint.

Think of a class as a character creator in a video game. You can use it to create many characters, each with different statistics.

## 2. Creating a class and an object

```python
class Player:
    def __init__(self, name, health):
        self.name = name
        self.health = health


hero = Player("Knight", 100)

print(hero.name)    # Knight
print(hero.health)  # 100
```

- `class` tells Python we are defining a class.
- `Player` is the class name. Class names normally use PascalCase.
- `__init__` is the initializer (often called the constructor in beginner lessons). Python calls it automatically when a new instance is created.
- `name` and `health` are parameters.
- `self.name` and `self.health` are instance attributes: data stored on this particular object.
- `Player("Knight", 100)` creates an instance of the class.
- The dot (.) lets us access an object's attributes and methods.

## 3. What is self?

The word `self` refers to the particular object using a method.

```python
hero = Player("Knight", 100)
wizard = Player("Wizard", 80)

print(hero.name)    # Knight
print(wizard.name)  # Wizard

hero.health = 75

print(hero.health)    # 75
print(wizard.health)  # 80
```

Changing one object's attributes does not change the other object's attributes in this example.

When you call a method, Python automatically passes the object as the first argument, called `self`. You do not supply it yourself.

## 4. Methods: functions inside a class

A method is a function defined inside a class. An instance method takes `self` as its first parameter.

```python
class Player:
    def __init__(self, name, health):
        self.name = name
        self.health = health

    def show_stats(self):
        print(f"{self.name}: {self.health} HP")

    def take_damage(self, damage):
        self.health = max(0, self.health - damage)

    def is_alive(self):
        return self.health > 0


hero = Player("Knight", 100)
hero.show_stats()       # Knight: 100 HP
hero.take_damage(25)
hero.show_stats()       # Knight: 75 HP
print(hero.is_alive())  # True
```

The method can read or change attributes belonging to the object. The built-in `max(0, value)` keeps health from going below zero. Assume damage is a nonnegative integer in this example.

## 5. Printing versus returning

Just like regular functions, methods can print information, return values, or update state.

```python
class Student:
    def __init__(self, name, grade):
        self.name = name
        self.grade = grade

    def show_grade(self):
        print(f"{self.name}: {self.grade}")

    def passed(self):
        return self.grade >= 70

    def update_grade(self, new_grade):
        self.grade = new_grade


student = Student("Sam", 65)
student.show_grade()        # Sam: 65
print(student.passed())     # False
student.update_grade(90)
print(student.passed())     # True
```

Notice that `passed()` returns a Boolean, while `update_grade()` changes the object's state.

## 6. Default values

You can give methods default parameters, just like regular functions.

```python
class Pet:
    def __init__(self, name, energy=100):
        self.name = name
        self.energy = energy


dog = Pet("Buddy")
cat = Pet("Luna", 60)

print(dog.energy)  # 100
print(cat.energy)  # 60
```

## 7. Objects can store lists and dictionaries

```python
class Backpack:
    def __init__(self, owner):
        self.owner = owner
        self.items = []

    def add_item(self, item):
        self.items.append(item)

    def show_items(self):
        for item in self.items:
            print(item)


bag = Backpack("Knight")
bag.add_item("Sword")
bag.add_item("Potion")
bag.show_items()
```

Create the list inside `__init__` so each backpack gets its own list. A second backpack starts empty.

## 8. Objects can interact with other objects

```python
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def take_damage(self, damage):
        self.health = max(0, self.health - damage)

    def attack(self, target):
        if self.health > 0 and target.health > 0:
            target.take_damage(self.attack_power)


hero = Character("Knight", 100, 25)
enemy = Character("Goblin", 80, 10)

hero.attack(enemy)
enemy.attack(hero)

print(hero.health)   # 90
print(enemy.health)  # 55
```

Here, `target` is another Character object. The attacking character uses its own attack power and calls a method on the target.

## 9. Common mistakes

- Forgetting `self` in an instance method definition.
- Writing `name = name` instead of `self.name = name` in the initializer.
- Calling `hero.show_stats` instead of `hero.show_stats()`.
- Passing `self` manually when calling a method.
- Using a temporary local variable instead of changing an attribute.
- Forgetting to use `return` when the caller needs the result.
- Creating a shared list outside the initializer when each object needs its own list.

## 10. Quick checks

1. What is the difference between a class and an object?
2. When does Python call `__init__`?
3. What does `self` refer to?
4. If two objects have different health values, does changing one change the other?
5. How is a method different from a regular function?

## 11. Practice

Complete [classes_practice.py](classes_practice.py) in class. It progresses from a simple Pet to a Backpack and an RPG Character. Complete [classes_homework.py](classes_homework.py) afterwards.

Run a file from the repository root:

```bash
python practice/exercises/classes/classes_practice.py
python practice/exercises/classes/classes_homework.py
```

Today's goal: create objects, store independent state, call methods, and make objects interact. Inheritance and other advanced OOP features can wait.
