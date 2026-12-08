import math
from typing import Any


def lookup(seed: str, p: int) -> str:
    # Discounting the letters from the original seed, the length (S) of the
    # sequence is given by the sum of the arithmetic series (1 + 2 + 3 + ...)
    # which can be evaluated in terms of the number of steps (n) using Gauss'
    # formula: S = n/2 * (1 + n). For an arbitrary position in the sequence (p,
    # 1-indexed), we can rearrange the formula to determine which step the
    # letter at p was added by. We also know that each step n appends n letters,
    # in reverse order, starting from index n (1-indexed). Calculating the full
    # length of the sequence after step n allows us to work out how many letters
    # p is from the end, which tells us how many letters it is from the start of
    # the original slice of copied letters, and therefore the position it was
    # copied from. Repeating this process, p decreasing on each iteration, until
    # p is a valid index into the original seed.
    while p > len(seed):
        p -= len(seed)
        n = math.ceil(-0.5 + math.sqrt(0.25 + 2 * p))
        l = n * (1 + n) // 2
        p = n + l - p
    return seed[p - 1]  # Switch from 1-indexing to 0-indexing!


def generate_password(seed: str, length: int, start: int) -> str:
    letters = [lookup(seed, i) for i in range(start, start + length)]
    return "".join(letters)


def run(text: str) -> tuple[Any, Any]:
    words = text.split()

    seed = words[1]
    start = int(words[4])
    length = int(words[7])

    password1 = generate_password(seed, length, start)
    password2 = generate_password(seed, length, start + 100000000000000)

    return password1, password2
