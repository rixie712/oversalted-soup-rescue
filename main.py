import os

# Oversalted Soup Rescue, first draft after team review.
ENTRY = """1. Ladle out one third of the broth into a jug; keep the vegetables.
2. Top the pot back up with unsalted water or stock, simmer 5 minutes.
3. Stir in 400 g canned unsalted tomatoes or 2 grated carrots; simmer 5 more minutes.
4. Add 1 teaspoon lemon juice or vinegar, taste, repeat once if still harsh.
5. Finish with 100 ml cream or 2 tablespoons unsalted butter, stir 1 minute.
Why it works: replacing broth truly dilutes the salt, while acid and fat
soften how salty each spoonful tastes."""


def main():
    """Write the entry where the judge expects it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
