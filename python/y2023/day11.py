def parse(data: str) -> tuple[list[tuple[int, int]], list[int], list[int]]:
    image = [line.strip() for line in data.splitlines() if line.strip()]
    galaxies, rows, cols = [], [], list(range(len(image[0])))
    for r, line in enumerate(image):
        if all(el == "." for el in line):
            rows.append(r)
        else:
            for c, el in enumerate(line):
                if el != ".":
                    cols = [col for col in cols if col != c]
                    galaxies.append((r, c))
    return galaxies, rows, cols


def expanded_distance(
    g1: tuple[int, int], g2: tuple[int, int], exrows: list[int], excols: list[int], exnum: int
) -> int:
    x1, y1 = min(g1[0], g2[0]), min(g1[1], g2[1])
    x2, y2 = max(g1[0], g2[0]), max(g1[1], g2[1])
    extra = sum(1 for r in exrows if x1 < r < x2) * (exnum - 1) + sum(1 for c in excols if y1 < c < y2) * (exnum - 1)
    return abs(g1[0] - g2[0]) + abs(g1[1] - g2[1]) + extra


def total_distance(data: str, exnum: int) -> int:
    galaxies, rows, cols = parse(data)
    return sum(
        expanded_distance(galaxies[g1], galaxies[g2], rows, cols, exnum)
        for g1 in range(len(galaxies) - 1)
        for g2 in range(g1 + 1, len(galaxies))
    )


def part_1(data: str) -> int:
    return total_distance(data, 2)


def part_2(data: str) -> int:
    return total_distance(data, 1_000_000)
