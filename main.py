"""Write a one-line pancake recipe to /output/entry.txt (fallback ./entry.txt)."""

import os

LINE = (
    "Whisk 2 c flour, 2 tsp baking powder, 1/2 tsp soda, 2 tbsp sugar, "
    "1/2 tsp salt; add 1.5 c buttermilk, 1 egg, 3 tbsp brown butter, "
    "keep lumpy, rest 10 min, fry med-low, flip as bubbles pop, edges set."
)


def main() -> None:
    text = LINE.strip() + "\n"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
