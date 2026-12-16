import os

TEXT = """1. Stop simmering; ladle out 2 cups of salty broth and set aside. (1 minute)
2. Add 3 cups hot unsalted water or unsalted stock; stir and taste. (2 minutes)
3. Add 1 peeled potato in chunks and 1 sliced carrot; simmer gently 12 minutes, then remove the potato if the soup tastes balanced.
4. Stir in 1 teaspoon lemon juice, 1 teaspoon sugar or honey, and 2 tablespoons cream or coconut milk for 1 minute.
5. If still salty, add 1 more cup water; only stir reserved broth back if you overshoot.
6. Serve hot with parsley.
It works because dilution lowers the salt concentration, while acid, sweetness, and fat rebalance flavor perception without masking the vegetables."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
