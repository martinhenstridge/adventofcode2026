from collections import defaultdict
from typing import Any

type Tree = tuple[int, int]


def count_aligned_squares(trees: set[Tree], rows: dict[int, list[int]]) -> int:
    count = 0

    for r, row in rows.items():
        for i, c in enumerate(row):
            for x in row[i + 1 :]:
                side = x - c
                if (r + side, c) not in trees:
                    continue
                if (r + side, x) not in trees:
                    continue
                count += 1

    return count


def count_rotated_squares(trees: set[Tree]) -> int:
    count = 0

    for tree in trees:
        for other in trees:
            if other == tree:
                continue

            r0, c0 = tree
            r1, c1 = other

            dr = r1 - r0
            dc = c1 - c0

            # Only check one quadrant
            if dr < 0:
                continue
            if dc <= 0:
                continue

            # Check for other two corners
            if (r0 + dc, c0 - dr) not in trees:
                continue
            if (r1 + dc, c1 - dr) not in trees:
                continue
            count += 1

    return count


def run(text: str) -> tuple[Any, Any]:
    trees = set()
    rows = defaultdict(list)

    for r, line in enumerate(text.splitlines()):
        for c, char in enumerate(line):
            if char == "#":
                trees.add((r, c))
                rows[r].append(c)

    aligned = count_aligned_squares(trees, rows)
    rotated = count_rotated_squares(trees)

    return aligned, rotated
