from collections import defaultdict
from typing import Any, Literal
from enum import Enum

type Coord = tuple[int, int]
type Board = dict[Coord, str]
type Neighbours = tuple[str, ...]

class Connection(Enum):
    UNKNOWN = 0
    CONNECTS = 1
    BLOCKED = 2


DIRECTIONS = (
    (-1, 0),  # above
    (+1, 0),  # below
    (0, -1),  # left
    (0, +1),  # right
)

CONNECTS_FROM = (
    ("|", "F", "7"),  # above
    ("|", "L", "J"),  # below
    ("-", "F", "L"),  # left
    ("-", "7", "J"),  # right
)

BLOCKED_FROM = (
    ("-", "L", "J", "#"),  # above
    ("-", "F", "7", "#"),  # below
    ("|", "7", "J", "#"),  # left
    ("|", "F", "L", "#"),  # right
)

MICROSECONDS = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}


def parse_board(text: str) -> Board:
    board = {}
    for row, line in enumerate(text.splitlines()):
        for col, char in enumerate(line):
            board[row, col] = char
    return board


def get_neighbours(board: Board, p: Coord) -> Neighbours:
    return tuple(
        board.get((p[0] + d[0], p[1] + d[1]), "#")
        for d in DIRECTIONS
    )


def get_connections(board: Board, p: Coord) -> list[Connection]:
    connections: list[Connection] = [Connection.UNKNOWN] * 4

    for i, d in enumerate(DIRECTIONS):
        q = (p[0] + d[0], p[1] + d[1])
        n = board.get(q, "#")
        if n == ".":
            connections[i] = Connection.UNKNOWN
        elif n in CONNECTS_FROM[i]:
            connections[i] = Connection.CONNECTS
        elif n in BLOCKED_FROM[i]:
            connections[i] = Connection.BLOCKED
        else:
            raise ValueError(n)

    return connections


def calculate_board_microseconds(board: Board) -> int:
    total = 0
    for p, t in board.items():
        print(p, t)
        factor = 1 + p[0] + 1000 * p[1]
        total += factor * MICROSECONDS.get(t, 0)
    return total


def run(text: str) -> tuple[Any, Any]:
    #text = TEXT2
    board = parse_board(text)

    #neighbours = get_neighbours(board, (0, 0))
    #for n in neighbours:
    #    print(n)

    placed = True
    while placed:
        placed = False
        for p, t in board.items():
            if t != ".":
                continue

            match get_connections(board, p):
                # Connects on two sides
                case [Connection.CONNECTS, Connection.CONNECTS, _, _]:
                    board[p] = "|"
                    placed = True
                case [_, _, Connection.CONNECTS, Connection.CONNECTS]:
                    board[p] = "-"
                    placed = True
                case [Connection.CONNECTS, _, Connection.CONNECTS, _]:
                    board[p] = "J"
                    placed = True
                case [Connection.CONNECTS, _, _, Connection.CONNECTS]:
                    board[p] = "L"
                    placed = True
                case [_, Connection.CONNECTS, Connection.CONNECTS, _]:
                    board[p] = "7"
                    placed = True
                case [_, Connection.CONNECTS, _, Connection.CONNECTS]:
                    board[p] = "F"
                    placed = True

                # Blocked on two sides
                case [Connection.BLOCKED, Connection.BLOCKED, _, _]:
                    board[p] = "-"
                    placed = True
                case [_, _, Connection.BLOCKED, Connection.BLOCKED]:
                    board[p] = "|"
                    placed = True
                case [Connection.BLOCKED, _, Connection.BLOCKED, _]:
                    board[p] = "F"
                    placed = True
                case [Connection.BLOCKED, _, _, Connection.BLOCKED]:
                    board[p] = "7"
                    placed = True
                case [_, Connection.BLOCKED, Connection.BLOCKED, _]:
                    board[p] = "L"
                    placed = True
                case [_, Connection.BLOCKED, _, Connection.BLOCKED]:
                    board[p] = "J"
                    placed = True

    #for k, v in board.items():
    #    print(k, v)

    microseconds = calculate_board_microseconds(board)

    return microseconds, None

TEXT0 = """\
F-7
|#|
L-J
"""


TEXT1 = """\
...#..
......
F...F.
L..7..
......
...#..
"""

TEXT2 = """\
..........
.|.F..|...
..|....-..
...L.F-..J
L...#...-.
.....-...|
..7#L..|..
|.........
..||..-.-.
..........
"""
