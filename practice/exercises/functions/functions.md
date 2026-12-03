# Python Functions

## 1. What is a function?

A function is a reusable block of code that performs a specific task. Instead of writing the same code over and over, we can write a function once and call it whenever we need it.

Think of a function as a machine: it can receive information, do something with it, and give back a result.

## 2. Creating and calling a function

We use the `def` keyword to define a function.

```python
def greet():
    print("Hello!")
    print("Welcome to Python!")

greet()
greet()
```

- `def` tells Python we are creating a function.
- `greet` is the function name.
- `()` holds any parameters the function needs.
- `:` marks the beginning of the function body.
- Indentation tells Python which instructions belong to the function.
- `greet()` calls the function and runs its code.

Defining a function does not automatically run its body. You must call it.

## 3. Parameters and arguments

Parameters allow functions to receive information.

```python
def greet(name):
    print(f"Hello, {name}!")

greet("Alex")
greet("Sam")
```

Output:

```text
Hello, Alex!
Hello, Sam!
```

`name` is a **parameter**: a variable defined in the function.

`"Alex"` and `"Sam"` are **arguments**: actual values passed into the function.

### Multiple parameters

```python
def introduce(name, age):
    print(f"My name is {name} and I am {age} years old.")

introduce("Alex", 12)
```

Arguments are matched to parameters in order unless you use keyword arguments.

## 4. Returning values

The `return` keyword sends a result back to the code that called the function.

```python
def add(a, b):
    return a + b

result = add(5, 3)
print(result)
```

Output: `8`

We can store, reuse, or combine returned values.

```python
total = add(10, 20) + add(3, 7)
print(total)  # 40
```

### `print()` versus `return`

```python
def show_total(a, b):
    print(a + b)

def calculate_total(a, b):
    return a + b

first = show_total(5, 3)      # Displays 8
second = calculate_total(5, 3)

print(first)   # None
print(second)  # 8
```

| `print()` | `return` |
| --- | --- |
| Displays information | Sends a value back |
| Does not give the caller the displayed value | Lets the caller reuse the result |
| Does not end the function | Ends the current function call |

A function that reaches its end without returning a value returns `None`.

## 5. Functions with conditions

```python
def is_even(number):
    if number % 2 == 0:
        return True
    else:
        return False

print(is_even(10))  # True
print(is_even(7))   # False
```

A function can return different values depending on a condition. Once a `return` runs, the function stops.

## 6. Functions with lists and loops

```python
def calculate_average(numbers):
    if len(numbers) == 0:
        return None

    total = 0
    for number in numbers:
        total += number

    return total / len(numbers)

scores = [90, 80, 100]
print(calculate_average(scores))  # 90.0
```

The list is passed into the function, the loop adds its values, and the function returns their average. The empty-list check prevents division by zero.

## 7. Functions with dictionaries

```python
def get_player_level(player):
    return player["level"]

hero = {"name": "Knight", "level": 5, "health": 100}
print(get_player_level(hero))  # 5
```

Functions can receive dictionaries, lists, strings, numbers, and other Python objects.

## 8. Default parameters and keyword arguments

```python
def greet(name, message="Welcome!"):
    print(f"Hello, {name}! {message}")

greet("Alex")
greet("Alex", "Ready to play?")
greet(message="Good morning!", name="Sam")
```

A default parameter is used when its argument is omitted. Keyword arguments let us specify parameters by name.

## 9. Variable scope

Variables created inside a function are usually local to that function.

```python
def calculate_damage(attack):
    damage = attack * 2
    return damage

result = calculate_damage(10)
print(result)  # 20
# print(damage)  # NameError: damage is not defined here
```

Use parameters to pass information into functions and `return` to pass results out.

## 10. Mini project: RPG battle system

```python
def attack(health, damage):
    remaining_health = health - damage
    if remaining_health < 0:
        remaining_health = 0
    return remaining_health


def is_alive(health):
    return health > 0


def show_status(name, health):
    print(f"{name} has {health} health remaining.")


monster_health = 100

while is_alive(monster_health):
    input("Press Enter to attack!")
    monster_health = attack(monster_health, 25)
    show_status("Monster", monster_health)

print("You defeated the monster!")
```

Each function has one responsibility. The loop uses the functions together to create a simple battle system.

## 11. Common mistakes

- Forgetting parentheses when calling a function: `greet` instead of `greet()`.
- Forgetting the colon or indentation after `def`.
- Passing the wrong number of arguments.
- Using `print()` when a reusable result needs to be returned.
- Placing `return` inside a loop accidentally, causing the function to end too early.
- Calling a function before its definition has been executed.

## 12. Practice challenges

Write and test your own functions. Do not hard-code the expected results inside them.

1. `say_hello(name)` — print a greeting using the person's name.
2. `multiply(a, b)` — return the product of two numbers.
3. `is_adult(age)` — return `True` if the age is at least 18, otherwise `False`.
4. `count_even(numbers)` — return the number of even integers in a list.
5. `find_largest(numbers)` — return the largest number in a nonempty list using a loop, without `max()`.
6. `calculate_total(prices)` — return the sum of a list of prices using a loop.
7. `get_inventory_total(inventory)` — receive a dictionary of item names and quantities, and return the total quantity.
8. **Bonus:** Add a `heal(health, amount, max_health)` function to the RPG project. Return the updated health without allowing it to exceed maximum health.

### Test examples

```python
print(multiply(4, 5))                  # 20
print(is_adult(12))                    # False
print(count_even([1, 2, 3, 4, 6]))    # 3
print(find_largest([-5, -2, -9]))      # -2
print(calculate_total([10, 20, 5]))    # 35
print(get_inventory_total({"sword": 2, "potion": 5}))  # 7
print(heal(90, 25, 100))               # 100
```

## Key takeaways

- Define a function using `def`.
- Call a function using its name and parentheses.
- Parameters receive information; arguments provide actual values.
- `return` sends information back to the caller.
- Functions make programs reusable, organized, and easier to test.
