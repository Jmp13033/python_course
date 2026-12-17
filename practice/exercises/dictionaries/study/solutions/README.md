# Teaching notes

Keep [practice answers](practice.py) and [homework answers](homework.py) closed during the first attempt. From the study directory, run `python check.py solution` to verify both sets.

- Ask Zen to point to the dictionary, one key and one value before typing. If he returns the whole dictionary in Q1, ask which shelf he wants.
- In Q2, ask what happens if the shop starts with five maps. A fixed answer of four fails on that inventory.
- In Q3, compare assigning to an existing key with assigning to a new key.
- In Q4, compare `stock.get(item, 0)` with `stock.get("item", 0)`. Which one reads the variable?
- In Q5, trace the running total on paper. A return inside the loop stops after the first shelf.

If time is short, stop after Q3. Resume with `python lesson.py 4`. The fruit shop gives Zen a second context for the same operations.
