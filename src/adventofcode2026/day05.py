from collections.abc import Callable
from typing import Any


def parse_button(text: str) -> Callable[[int], int]:
    button = text.strip("[]")

    if button == "oct":
        return lambda n: int(f"{n:o}")

    if button == "bksp":
        return lambda n: n // 10

    if button.startswith("*"):
        return lambda n: n * int(button[1:])

    if button.startswith("/"):
        return lambda n: n // int(button[1:])

    if "->" in button:
        old, new = button.split("->")
        return lambda n: int(str(n).replace(old, new))

    return lambda n: 10 * n + int(button)


def run(text: str) -> tuple[Any, Any]:
    buttons = [parse_button(word) for word in text.split()]
    reached = {0}
    new = set()

    for _ in range(3):
        new.clear()
        for button in buttons:
            for n in reached:
                o = button(n)
                new.add(o)
        reached |= new
    sum1 = sum(reached)

    while new:
        new.clear()
        for button in buttons:
            for n in reached:
                o = button(n)
                if o >= 10000:
                    continue
                if o in reached:
                    continue
                new.add(o)
        reached |= new
    sum2 = sum(reached)

    return sum1, sum2
