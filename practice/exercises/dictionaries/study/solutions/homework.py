# Q1. Return the number of pears.
def q1(fruit):
    return fruit["pear"]


# Q2. Sell one apple. There is always at least one.
def q2(fruit):
    fruit["apple"] -= 1
    return fruit


# Q3. Add a new key "plum" with a quantity of 6.
def q3(fruit):
    fruit["plum"] = 6
    return fruit


# Q4. Return the count of the requested kind, or 0 when missing.
def q4(fruit, kind):
    return fruit.get(kind, 0)


# Q5. Bonus. How many pieces of fruit are there altogether?
def q5(fruit):
    total = 0
    for count in fruit.values():
        total += count
    return total
