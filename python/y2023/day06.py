import math


def part_1(data: str) -> int:
    races = [list(map(int, line.split()[1:])) for line in data.splitlines()]
    total = 1

    for race in zip(races[0], races[1]):
        total *= sum(1 for i in range(1, race[0]) if i * (race[0] - i) > race[1])

    return total


def part_2(data: str) -> int:
    time, dist = (int(line.split(":")[1].replace(" ", "")) for line in data.splitlines()[:2])
    lo = (time - math.isqrt(time * time - 4 * dist)) // 2
    while lo * (time - lo) <= dist:
        lo += 1
    return time - 2 * lo + 1
