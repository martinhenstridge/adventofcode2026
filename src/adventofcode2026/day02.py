from collections import Counter
from typing import Any

WAYPOINT_LETTERS = "roygbv"
WAYPOINT_INDICES = {w: i for i, w in enumerate(WAYPOINT_LETTERS)}
WAYPOINT_COUNT = len(WAYPOINT_LETTERS)


def distance_between(a: str, b: str) -> int:
    d = WAYPOINT_INDICES[b] - WAYPOINT_INDICES[a]
    if d <= 0:
        d += WAYPOINT_COUNT
    return d


def program_distance(program: str) -> int:
    distance = 0

    curr_waypoint = "r"
    for next_waypoint in program:
        distance += distance_between(curr_waypoint, next_waypoint)
        curr_waypoint = next_waypoint

    return distance


def program_furthest(program: str) -> int:
    total = 0
    counts = Counter(program)

    curr_waypoint = "r"
    while counts:
        next_waypoint, distance = max(
            [(w, distance_between(curr_waypoint, w)) for w in counts],
            key=lambda p: p[1],
        )
        total += distance
        total += WAYPOINT_COUNT * (counts[next_waypoint] - 1)
        del counts[next_waypoint]
        curr_waypoint = next_waypoint

    return total


def run(text: str) -> tuple[Any, Any]:
    program = text.strip()

    distance = program_distance(program)
    furthest = program_furthest(program)

    return distance, furthest
