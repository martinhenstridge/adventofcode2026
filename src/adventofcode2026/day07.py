from collections.abc import Mapping
from typing import Any

import numpy as np


def parse_coord(text: str) -> complex:
    x, y = text.split(",")
    return complex(int(x), int(y))


def format_coord(coord: complex) -> str:
    x = int(coord.real)
    y = int(coord.imag)
    return f"{x},{y}"


def solve_equations(text: str) -> Mapping[str, complex]:
    locations = set()
    mat_elems = []
    vec = []

    for line in text.splitlines():
        match line.split():
            case a, "is", "at", xy:
                mat_row = {a: 1}
                vec_row = parse_coord(xy)
            case a, "is", xy, "from", b:
                mat_row = {a: 1, b: -1}
                vec_row = parse_coord(xy)
            case a, "is", "between", b, "and", c:
                mat_row = {a: 2, b: -1, c: -1}
                vec_row = complex(0)
            case _:
                raise ValueError(line)

        locations |= set(mat_row)
        mat_elems.append(mat_row)
        vec.append(vec_row)

    width = len(locations)
    idx_to_loc = sorted(locations)
    loc_to_idx = {loc: idx for idx, loc in enumerate(idx_to_loc)}

    mat = []
    for elems in mat_elems:
        row = [0] * width
        for loc, val in elems.items():
            row[loc_to_idx[loc]] = val
        mat.append(row)

    solution = np.linalg.lstsq(mat, vec)[0].round()
    return {idx_to_loc[idx]: val for idx, val in enumerate(solution)}


def run(text: str) -> tuple[Any, Any]:
    locations = solve_equations(text)

    shovel = locations["SHOVEL"]
    x = locations["X"]

    return format_coord(shovel), format_coord(x)
