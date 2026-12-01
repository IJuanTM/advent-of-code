from collections import defaultdict
from itertools import combinations


def parse(data: str) -> list[str]:
    return data.split()


def part_1(data: str) -> int:
    grid = parse(data)
    locations = defaultdict(set)
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell != ".":
                locations[cell].add((r, c))

    antinodes = set()
    for loc_set in locations.values():
        for (r1, c1), (r2, c2) in combinations(loc_set, 2):
            dr, dc = r1 - r2, c1 - c2
            for nr, nc in [(r1 + dr, c1 + dc), (r2 - dr, c2 - dc)]:
                if 0 <= nr < len(grid) and 0 <= nc < len(grid[0]):
                    antinodes.add((nr, nc))

    return len(antinodes)


def part_2(data: str) -> int:
    grid = parse(data)
    locations = defaultdict(set)
    rows, cols = len(grid), len(grid[0])
    for r, row in enumerate(grid):
        for c, cell in enumerate(row):
            if cell != ".":
                locations[cell].add((r, c))

    antinodes = set()
    for loc_set in locations.values():
        for (r1, c1), (r2, c2) in combinations(loc_set, 2):
            dr, dc = r1 - r2, c1 - c2

            r, c = r1, c1
            while 0 <= r < rows and 0 <= c < cols:
                antinodes.add((r, c))
                r += dr
                c += dc

            r, c = r2, c2
            while 0 <= r < rows and 0 <= c < cols:
                antinodes.add((r, c))
                r -= dr
                c -= dc

    return len(antinodes)
