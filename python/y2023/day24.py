import math
import re
from fractions import Fraction
from typing import NamedTuple

MIN, MAX = 200000000000000, 400000000000000


class Hailstone(NamedTuple):
    x: int
    y: int
    z: int
    dx: int
    dy: int
    dz: int


def parse(data: str) -> list[Hailstone]:
    return [Hailstone(*map(int, re.split(r"\s*[,@]\s*", line))) for line in data.splitlines()]


def part_1(data: str) -> int:
    hailstones = parse(data)
    count = 0

    for i, h1 in enumerate(hailstones[:-1]):
        for h2 in hailstones[i + 1 :]:
            a1 = h1.dy / h1.dx
            b1 = h1.y - a1 * h1.x
            a2 = h2.dy / h2.dx
            b2 = h2.y - a2 * h2.x
            if math.isclose(a1, a2):
                count += math.isclose(b1, b2)
                continue
            cx = (b2 - b1) / (a1 - a2)
            cy = cx * a1 + b1
            in_future = (cx > h1.x) == (h1.dx > 0) and (cx > h2.x) == (h2.dx > 0)
            if in_future and MIN <= cx <= MAX and MIN <= cy <= MAX:
                count += 1

    return count


def solve_linear(rows: list[list[Fraction]]) -> list[Fraction]:
    n = len(rows)
    for col in range(n):
        pivot = next(r for r in range(col, n) if rows[r][col] != 0)
        rows[col], rows[pivot] = rows[pivot], rows[col]
        for r in range(n):
            if r != col and rows[r][col] != 0:
                factor = rows[r][col] / rows[col][col]
                rows[r] = [a - factor * b for a, b in zip(rows[r], rows[col])]
    return [rows[i][n] / rows[i][i] for i in range(n)]


def rock_plane(hailstones: list[Hailstone], a: str, b: str) -> tuple[Fraction, Fraction]:
    # (P - p_i) x (V - v_i) = 0 for every hailstone; subtracting two of these cancels the nonlinear P x V term
    def axes(h: Hailstone) -> tuple[int, int, int, int]:
        return getattr(h, a), getattr(h, b), getattr(h, "d" + a), getattr(h, "d" + b)

    ai, bi, dai, dbi = axes(hailstones[0])
    rows = []
    for h in hailstones[1:5]:
        aj, bj, daj, dbj = axes(h)
        rows.append(
            [
                Fraction(v)
                for v in (
                    dbi - dbj,
                    daj - dai,
                    bj - bi,
                    ai - aj,
                    ai * dbi - bi * dai - aj * dbj + bj * daj,
                )
            ]
        )
    pa, pb, _, _ = solve_linear(rows)
    return pa, pb


def part_2(data: str) -> int:
    hailstones = parse(data)
    x, y = rock_plane(hailstones, "x", "y")
    _, z = rock_plane(hailstones, "x", "z")
    return int(x + y + z)
