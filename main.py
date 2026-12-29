"""One-line recipe for the perfect grilled cheese sandwich.

The entry is assembled from named parts so each choice -- crust,
filling, cook, and rest -- stays easy to read and tweak. The final
line must fit the contest limit: one sentence, at most 200
characters, with no line breaks.
"""

import os

# Mayo edge-to-edge browns evenly and crisps without burning the
# way butter can; 1/2-inch sourdough is sturdy enough for the fill.
CRUST = "Brush sourdough with 2 tsp mayo + 1 tsp butter,"

# Grated cheese melts faster and more evenly than slices. Gruyere
# brings the nutty pull, sharp cheddar brings the bite; the ratio
# keeps either one from taking over.
FILLING = "fill 35g aged cheddar, 30g Gruyère, 10g caramelized shallots, 1 tsp Dijon;"

# Low heat plus a lid melts the middle before the crust over-browns.
# Three minutes a side is enough for stray shreds at the rim to
# fry into a lacy frico edge.
COOK = "press 3.5 min at 300°F, flip, cover 2.5 min,"

# A short rest lets the cheese set just enough to cut cleanly
# instead of spilling out on the board.
REST = "rest 2 min, slice diagonally."

LIMIT = 200
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"


def build_line() -> str:
    """Join the named recipe parts into the single entry line."""
    parts = [CRUST, FILLING, COOK, REST]
    return " ".join(parts).strip()


def check(line: str) -> None:
    """Assert the line obeys the one-sentence contest rules."""
    assert line, "line must not be empty"
    assert len(line) <= LIMIT, f"line is {len(line)} chars, limit {LIMIT}"
    assert "\n" not in line, "line must not contain a newline"
    assert "\r" not in line, "line must not contain a carriage return"
    assert line.endswith("."), "line must end with a period"
    # Decimal points in timings are not sentence breaks.
    assert line.count(". ") == 0, "line must be exactly one sentence"


def emit(line: str) -> None:
    """Write the entry line to /output/entry.txt, creating the dir."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    target = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


def main() -> None:
    recipe = build_line()
    check(recipe)
    emit(recipe)
    print(recipe)
    print(len(recipe))


if __name__ == "__main__":
    main()
