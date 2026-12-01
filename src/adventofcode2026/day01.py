from collections import Counter
from typing import Any


def run(text: str) -> tuple[Any, Any]:
    ids = text.splitlines()
    ranked = Counter(ids).most_common()

    product1 = 1
    for k, _ in ranked[:3]:
        product1 *= int(k)

    product2 = 1
    for k, _ in ranked[-3:]:
        product2 *= int(k)

    return product1, product2
