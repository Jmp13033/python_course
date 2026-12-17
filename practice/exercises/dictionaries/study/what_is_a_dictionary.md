# What is a dictionary?

Think of a shop shelf. Each label tells you **what** is on the shelf. The number beside it tells you **how many** are left. Python calls the label a **key** and the matching number a **value**. A dictionary keeps those pairs together.

~~~python
stock = {"potion": 3, "shield": 1, "map": 2}
~~~

| Key | Value |
| --- | --- |
| "potion" | 3 |
| "shield" | 1 |
| "map" | 2 |

The braces hold the dictionary. A colon pairs one key with its value. Commas separate the pairs. A key can appear only once in the finished dictionary.

## Read it aloud

~~~python
print(stock["map"])
~~~

Ask the shop for the value under the key "map". Python prints 2. The quotes tell Python that "map" is text. Square brackets let you look up a particular key.

## Follow one change

~~~python
stock["map"] = stock["map"] + 1
~~~

Read the right side first. Two maps plus one gives three. The left side tells Python where to put the answer. The other shelves stay the same.

**Your turn** — If we get another shield, which key changes? What is its new value? Open practice.py and start lesson.py.

In the exercises, `return` hands an answer back to the checker. Printing alone only displays it. For changes, the return line is already written for you.
