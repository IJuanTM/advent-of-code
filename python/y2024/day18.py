from bisect import bisect_left
from collections import deque

SIZE = 71


def parse(data: str) -> list[tuple[int, int]]:
    return [(int(x), int(y)) for x, y in (line.strip().split(",") for line in data.splitlines())]


def shortest(blocked: set[tuple[int, int]]) -> int | None:
    queue = deque([((0, 0), 0)])
    visited = {(0, 0)}
    while queue:
        (x, y), steps = queue.popleft()
        if (x, y) == (SIZE - 1, SIZE - 1):
            return steps
        for nxt in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nxt[0] < SIZE and 0 <= nxt[1] < SIZE and nxt not in visited and nxt not in blocked:
                visited.add(nxt)
                queue.append((nxt, steps + 1))
    return None


def part_1(data: str) -> int | None:
    return shortest(set(parse(data)[:1024]))


def part_2(data: str) -> str | None:
    corrupted = parse(data)
    fallen = bisect_left(range(len(corrupted) + 1), True, key=lambda k: shortest(set(corrupted[:k])) is None)
    if fallen > len(corrupted):
        return None
    x, y = corrupted[fallen - 1]
    return f"{x},{y}"
