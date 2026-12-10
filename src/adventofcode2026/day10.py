import heapq
import math
from collections import defaultdict
from typing import Any

type P = tuple[int, int]
type Maze = dict[P, str]

DIRECTIONS = (
    (+1, 0),
    (-1, 0),
    (0, +1),
    (0, -1),
)


def parse_region(text: str) -> tuple[Maze, list[P], list[P]]:
    maze = {}
    robots = []
    shelters = []
    for r, line in enumerate(text.splitlines()):
        for c, char in enumerate(line):
            p = (r, c)
            if char == "#":
                continue
            maze[p] = char
            if char == "@":
                robots.append(p)
            elif char == "S":
                shelters.append(p)
    return maze, robots, shelters


def try_move(maze: Maze, p: P, d: P) -> P:
    q = (p[0] + d[0], p[1] + d[1])
    return q if q in maze else p


def manhattan(a: P, b: P) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def solve_maze(maze: Maze, starts: list[P], goals: list[P]) -> int:
    best = defaultdict(lambda: math.inf)

    frontier = []
    heapq.heappush(frontier, (0, 0, *starts))

    while frontier:
        _, cost, *ps = heapq.heappop(frontier)
        if all(maze[p] == "S" for p in ps):
            return cost

        cost += 1
        for d in DIRECTIONS:
            qs = tuple(try_move(maze, p, d) for p in ps)
            if cost < best[qs]:
                best[qs] = cost
                pri = cost + max(manhattan(q, g) for q, g in zip(qs, goals))
                heapq.heappush(frontier, (pri, cost, *qs))

    assert False


def run(text: str) -> tuple[Any, Any]:
    product1 = 1
    product2 = 1

    for region in text.split("\n\n"):
        maze, robots, shelters = parse_region(region)

        product1 *= sum(
            solve_maze(maze, [robot], [shelter])
            for robot, shelter in zip(robots, shelters)
        )
        product2 *= solve_maze(maze, robots, shelters)

    return product1, product2
