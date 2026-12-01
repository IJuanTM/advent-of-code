from collections.abc import Callable
from operator import add, sub


def parse(data: str) -> list[list[int]]:
    return [list(map(int, line.split())) for line in data.splitlines()]


def extrapolate(values: list[int], pos: int, op: Callable[[int, int], int]) -> int:
    return op(values[pos], extrapolate([*map(sub, values[1:], values)], pos, op)) if values else 0


def part_1(data: str) -> int:
    return sum(extrapolate(values, -1, add) for values in parse(data))


def part_2(data: str) -> int:
    return sum(extrapolate(values, 0, sub) for values in parse(data))
