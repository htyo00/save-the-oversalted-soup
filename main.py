import os

ENTRY = """1. Taste once, then ladle one-third of the broth into a jug and keep it; leave every vegetable in the pot.
2. Replace it with the same amount of hot unsalted water or stock, plus 2 diced potatoes or 1 cup frozen peas and carrots.
3. Simmer gently 12 minutes, until the new vegetables are tender. Taste again.
4. Still salty? Repeat once, smaller. Then stir in 1 teaspoon lemon juice or vinegar and a pinch of sugar.
5. Serve over unsalted rice, pasta or thick bread, with yogurt or cream on top. No salt at the table.
Why it works: only dilution truly lowers salt; unsalted bulk spreads what remains over more food.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
