from enum import Enum
from typing import Any

type Coord = tuple[int, int]
type Board = dict[Coord, str]


class N(Enum):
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
    ".": 0,
    "#": 0,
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


def get_neighbours(board: Board, p: Coord) -> list[N]:
    connections: list[N] = [N.UNKNOWN] * 4

    for i, d in enumerate(DIRECTIONS):
        q = (p[0] + d[0], p[1] + d[1])
        n = board.get(q, "#")
        if n == ".":
            connections[i] = N.UNKNOWN
        elif n in CONNECTS_FROM[i]:
            connections[i] = N.CONNECTS
        elif n in BLOCKED_FROM[i]:
            connections[i] = N.BLOCKED

    return connections


def find_options(board: Board, p: Coord) -> set[str]:
    r, c = p
    ns = [board.get((r + dr, c + dc), "#") for (dr, dc) in DIRECTIONS]

    options = {"|", "-", "F", "7", "L", "J"}

    if ns[0] in CONNECTS_FROM[0]:
        options.discard("-")
        options.discard("F")
        options.discard("7")
    if ns[1] in CONNECTS_FROM[1]:
        options.discard("-")
        options.discard("L")
        options.discard("J")
    if ns[2] in CONNECTS_FROM[2]:
        options.discard("|")
        options.discard("F")
        options.discard("L")
    if ns[3] in CONNECTS_FROM[3]:
        options.discard("|")
        options.discard("7")
        options.discard("J")

    if ns[0] in BLOCKED_FROM[0]:
        options.discard("|")
        options.discard("L")
        options.discard("J")
    if ns[1] in BLOCKED_FROM[1]:
        options.discard("|")
        options.discard("F")
        options.discard("7")
    if ns[2] in BLOCKED_FROM[2]:
        options.discard("-")
        options.discard("7")
        options.discard("J")
    if ns[3] in BLOCKED_FROM[3]:
        options.discard("-")
        options.discard("F")
        options.discard("L")

    return options


def fill_known(board: Board) -> None:
    placed = True

    while placed:
        placed = False

        for p, t in board.items():
            if t != ".":
                continue

            neighbours = get_neighbours(board, p)
            if neighbours.count(N.UNKNOWN) > 2:
                continue

            placed_one = True
            match neighbours:
                # Connects on two sides
                case [N.CONNECTS, N.CONNECTS, _, _]:
                    board[p] = "|"
                case [_, _, N.CONNECTS, N.CONNECTS]:
                    board[p] = "-"
                case [N.CONNECTS, _, N.CONNECTS, _]:
                    board[p] = "J"
                case [N.CONNECTS, _, _, N.CONNECTS]:
                    board[p] = "L"
                case [_, N.CONNECTS, N.CONNECTS, _]:
                    board[p] = "7"
                case [_, N.CONNECTS, _, N.CONNECTS]:
                    board[p] = "F"

                # Blocked on two sides
                case [N.BLOCKED, N.BLOCKED, _, _]:
                    board[p] = "-"
                case [_, _, N.BLOCKED, N.BLOCKED]:
                    board[p] = "|"
                case [N.BLOCKED, _, N.BLOCKED, _]:
                    board[p] = "F"
                case [N.BLOCKED, _, _, N.BLOCKED]:
                    board[p] = "7"
                case [_, N.BLOCKED, N.BLOCKED, _]:
                    board[p] = "L"
                case [_, N.BLOCKED, _, N.BLOCKED]:
                    board[p] = "J"

                case _:
                    placed_one = False

            if placed_one:
                placed = True


def calculate_board_microseconds(board: Board) -> int:
    total = 0
    for p, t in board.items():
        factor = 1 + p[0] + 1000 * p[1]
        total += factor * MICROSECONDS[t]
    return total


def is_valid(board: Board) -> bool:
    for p, t in board.items():
        ns = get_neighbours(board, p)


def loop_size(board: Board, start: Coord) -> int:
    p = start
    match board[p]:
        case "#" | ".":
            return 0
        case "|":
            d = (+1, 0)
        case "-":
            d = (0, +1)
        case "F":
            d = (0, +1)
        case "7":
            d = (0, -1)
        case "L":
            d = (0, +1)
        case "J":
            d = (0, -1)

    count = 0
    while True:
        p = p[0] + d[0], p[1] + d[1]

        count += 1
        if p == start:
            return count

        match board.get(p, "#"):
            case "." | "#":
                return 0
            case "|" | "-":
                pass
            case "F":
                d = (0, +1) if d == (-1, 0) else (+1, 0)
            case "7":
                d = (0, -1) if d == (-1, 0) else (+1, 0)
            case "L":
                d = (0, +1) if d == (+1, 0) else (-1, 0)
            case "J":
                d = (0, -1) if d == (+1, 0) else (-1, 0)


def pick_unknown(board: Board) -> Coord:
    for p, t in board.items():
        if t == ".":
            return p
    assert False


def fill_all(board: Board) -> Board:
    target = len(board) - sum(1 for t in board.values() if t == "#")

    candidates = [board]
    while candidates:
        print(len(candidates))
        board = candidates.pop()
        print("   ", sum(1 for t in board.values() if t == "."))
        p = pick_unknown(board)
        options = find_options(board, p)
        #print(p, options)

        for o in sorted(options):
            #print("OPTION:", p, o)

            b = board.copy()
            b[p] = o
            fill_known(b)

            loop = False
            for q in b:
                size = loop_size(b, q)
                if size == target:
                    #print(f"  {o}: complete")
                    return b
                elif size != 0:
                    #print(f"  {o}: loop ({size})")
                    loop = True
                    break

            if not loop:
                candidates.append(b)
                #print(f"  {o}: valid")

            #        if len(valid_options) == 1:
            #            _, b = valid_options.popitem()
            #            board = b
            #        elif len(valid_options) == 0:
            #            print("dead end!")
            #            draw(board)
            #            assert False
            #        else:
            #            print("split!")
            #            draw(board)
            #            for o, b in valid_options.items():
            #                print(o)
            #                draw(b)
            #            input()

        #if not changed:
        #    draw(board)
        #    for o in options:
        #        print()
        #        b = board.copy()
        #        b[p] = o
        #        b = fill_known(b)
        #        draw(b)
        #    assert False
    assert False


def run(text: str) -> tuple[Any, Any]:
    text = TEXT2
    board = parse_board(text)

    fill_known(board)
    microseconds1 = calculate_board_microseconds(board)

    filled = fill_all(board)
    microseconds2 = calculate_board_microseconds(filled)

    return microseconds1, microseconds2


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

CHARS = {
    "|": "\u2502",
    "-": "\u2500",
    "F": "\u256d",
    "7": "\u256e",
    "L": "\u2570",
    "J": "\u256f",
    "#": "\u25a0",
    ".": "\u00b7",
}


def draw(board: Board) -> None:
    rows = 1 + max(p[0] for p in board)
    cols = 1 + max(p[1] for p in board)

    chars = []
    for _ in range(rows):
        chars.append([""] * cols)

    chars = [[None for _ in range(cols)] for _ in range(rows)]
    for (r, c), t in board.items():
        chars[r][c] = CHARS[t]
    for i, row in enumerate(chars):
        print(f"{i:0>3}", "".join(row))
