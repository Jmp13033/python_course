# One trip to the game shop

You have 20 gold, an empty backpack and one shopping trip. Can you buy a shield? What happens if you try to buy a sword?

## Start together · 10 minutes

From the python_course folder, run these commands.

~~~powershell
Set-Location practice/exercises/game_shop
python lesson.py
~~~

Open [lesson.py](lesson.py) beside the terminal. Follow the potion from the price list to the backpack. Run the program twice, once with yes and once with no.

1. Which variable holds one item? Which one holds all the prices?
2. Before changing the starting gold to 4, predict what will happen if you say yes. Try it.
3. Change the starting gold to 5. Why does the purchase work now?

## Your turn · 20 minutes

Open [practice.py](practice.py). Run it once with `python practice.py`. The player and shop are ready. You write three small pieces. Save and run after each one.

1. **Show the shop.** Replace the first pass with a loop. You should see three items and their prices.
2. **Check the price.** Replace the second pass with a comparison that returns True or False. Try buying a shield. The game should tell you that you can afford it.
3. **Pack the item.** Replace the last pass with two lines that spend the gold and add the item to the backpack. Run again to see your receipt.

Each run starts a new trip. Type the item name in lowercase.

| Try buying | Gold left | Backpack |
| --- | --- | --- |
| potion | 15 | ['potion'] |
| shield | 0 | ['shield'] |
| sword | 20 | [] |
| apple | 20 | [] |

## Make it yours · 5 minutes

Add a map that costs 8 gold. Can you make it appear in the shop just by changing the dictionary? Buy it and check that you have 12 gold left.

**Optional challenge** — Use a while loop to let the player shop again until they type quit. Create the player once, before the loop. Buy two potions and check that both are in the backpack with 10 gold left.

**Teacher prompt** — Ask Zen to explain what changes in the player object after a purchase and what stays the same in the shop. [Completed example](solutions/practice.py)
