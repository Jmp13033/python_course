# Q1. Return the number of potions.
def q1(stock):
    return stock["potion"]


# Q2. Two more maps arrive. Increase the current map count by 2.
def q2(stock):
    stock["map"] += 2
    return stock


# Q3. A new shelf holds 4 ropes. Add the key "rope" with value 4.
def q3(stock):
    stock["rope"] = 4
    return stock


# Q4. Return the count for the requested item, or 0 if missing.
# item is a variable holding a key, such as "shield" or "torch".
def q4(stock, item):
    return stock.get(item, 0)


# Q5. Count every individual item. Use a loop to add each quantity.
def q5(stock):
    total = 0
    for count in stock.values():
        total += count
    return total
