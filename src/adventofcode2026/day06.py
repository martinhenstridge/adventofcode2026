import itertools
from collections import defaultdict
from collections.abc import Mapping, Sequence
from typing import Any

type Grid = Mapping[str, set[str]]
type Coord = tuple[int, int]
type Coords = Mapping[str, Coord]


def parse_grid(text: str) -> Grid:
    grid: defaultdict[str, set[str]] = defaultdict(set)
    for line in text.splitlines():
        a, bs = line.split("-")
        for b in bs.split(","):
            grid[a].add(b)
            grid[b].add(a)
    return grid


def find_corners(grid: Grid) -> Sequence[str]:
    return [a for a, bs in grid.items() if len(bs) == 2]


def find_middle(grid: Grid, corners: Sequence[str]) -> str:
    # Expand from each corner until all four frontiers overlap
    visited = {c: set() for c in corners}
    frontiers = {c: {c} for c in corners}
    overlap = set()

    while not overlap:
        for c in corners:
            visited[c] |= frontiers[c]
            new_frontier = set()
            for l in frontiers[c]:
                for n in grid[l]:
                    if n not in visited[c]:
                        new_frontier.add(n)
            frontiers[c] = new_frontier
        overlap = set.intersection(*frontiers.values())

    return overlap.pop()


def flatten_grid(grid: Grid, corners: Sequence[str]) -> Coords:
    start = corners[0]
    coords = {start: (0, 0)}
    frontier = [start]

    generation = 0
    while frontier:
        generation += 1
        new_frontier = set()

        # First, place all lights with two already-coords neighbours.
        for a, b in itertools.pairwise(frontier):
            l = (grid[a] & grid[b]).difference(coords).pop()
            ax, ay = coords[a]
            bx, by = coords[b]

            coords[l] = max(ax, bx), max(ay, by)
            new_frontier.add(l)

        # Second, place any remaining lights with only one-already coords
        # neighbour. There will be none once past halfway.
        edge = grid[frontier[0]].difference(coords)
        if edge:
            l = edge.pop()
            coords[l] = (0, generation)
            new_frontier.add(l)
        edge = grid[frontier[-1]].difference(coords)
        if edge:
            l = edge.pop()
            coords[l] = (generation, 0)
            new_frontier.add(l)

        frontier = sorted(new_frontier, key=lambda l: coords[l])

    return coords


def translated(coords: Coords, dx: int, dy: int) -> Coords:
    return {k: (x + dx, y + dy) for k, (x, y) in coords.items()}


def rotated(coords: Coords) -> Coords:
    return {k: (-y, x) for k, (x, y) in coords.items()}


def flipped(coords: Coords) -> Coords:
    return {k: (-x, y) for k, (x, y) in coords.items()}


def orient_grid(coords: Coords, constraints: Coords) -> Coords:
    fixed = next(iter(constraints))
    x0, y0 = constraints[fixed]

    for _ in range(2):
        for _ in range(4):
            x, y = coords[fixed]
            coords = translated(coords, x0 - x, y0 - y)
            if all(coords[l] == c for l, c in constraints.items()):
                return coords
            coords = rotated(coords)
        coords = flipped(coords)

    assert False


def run(text: str) -> tuple[Any, Any]:
    grid = parse_grid(text)
    corners = find_corners(grid)

    middle = find_middle(grid, corners)
    flattened = flatten_grid(grid, corners)
    oriented = orient_grid(
        flattened,
        {
            "1": (47, 30),
            "2": (29, 59),
            "3": (56, 35),
        },
    )
    x2026, y2026 = oriented["2026"]

    return middle, f"{x2026},{y2026}"
