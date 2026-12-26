"""One-line recipe for the perfect grilled cheese sandwich."""

import os

# Mayo crust outside, two grated cheeses inside, frico edges as the trick.
CRUST = "Mayo both outsides of thick sourdough,"
FILLING = "layer grated sharp cheddar and Gruyère with Dijon,"
TRICK = "let cheese spill to the edges for frico,"
COOK = "cover on low 4 minutes a side, rest 1 minute."
LIMIT = 200


def build_line() -> str:
    parts = [CRUST, FILLING, TRICK, COOK]
    return " ".join(parts).strip()


def check(line: str) -> None:
    assert line, "line must not be empty"
    assert len(line) <= LIMIT, len(line)
    assert "\n" not in line


def emit(line: str) -> None:
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    recipe = build_line()
    check(recipe)
    emit(recipe)
