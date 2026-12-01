import re


def parse(data: str) -> list[list[int]]:
    return [list(map(int, re.findall(r"-?\d+", line))) for line in data.splitlines()]


def part_1(data: str) -> int:
    bots = parse(data)
    w, h = 101, 103
    a = b = c = d = 0

    for x, y, dx, dy in bots:
        x = (x + dx * 100) % w
        y = (y + dy * 100) % h

        if x > w // 2 and y > h // 2:
            a += 1
        elif x > w // 2 and y < h // 2:
            b += 1
        elif x < w // 2 and y > h // 2:
            c += 1
        elif x < w // 2 and y < h // 2:
            d += 1

    return a * b * c * d


def part_2(data: str) -> int:
    bots = parse(data)
    min_time = 0
    min_danger = float("inf")

    w, h = 101, 103

    for t in range(10000):
        a = b = c = d = 0

        for x, y, dx, dy in bots:
            x = (x + dx * t) % w
            y = (y + dy * t) % h

            if x > w // 2 and y > h // 2:
                a += 1
            elif x > w // 2 and y < h // 2:
                b += 1
            elif x < w // 2 and y > h // 2:
                c += 1
            elif x < w // 2 and y < h // 2:
                d += 1

        danger_value = a * b * c * d
        if danger_value < min_danger:
            min_danger = danger_value
            min_time = t

    return min_time
