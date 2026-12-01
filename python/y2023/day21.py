from collections import defaultdict, deque

NEIGHBORS = [(1, 0), (-1, 0), (0, 1), (0, -1)]

type Point = tuple[int, int]


def parse(data: str) -> tuple[dict[Point, str], Point, int, int]:
    content = [line.strip() for line in data.splitlines()]
    grid = {(x, y): v for y, row in enumerate(content) for x, v in enumerate(row)}
    start = next(p for p, v in grid.items() if v == "S")
    return grid, start, len(content[0]), len(content)


def part_1(data: str) -> int:
    grid, start, _, _ = parse(data)
    visited: defaultdict[int, set[Point]] = defaultdict(set)
    visited[0].add(start)

    for s in range(64):
        for x, y in visited[s]:
            for dx, dy in NEIGHBORS:
                if grid.get((x + dx, y + dy)) in [".", "S"]:
                    visited[s + 1].add((x + dx, y + dy))

    return len(visited[len(visited) - 1])


def part_2(data: str) -> int:
    grid, start, w, h = parse(data)
    steps = 26501365
    samples = [steps % w + k * w for k in range(3)]
    dist = {start: 0}
    queue = deque([start])

    while queue:
        x, y = queue.popleft()
        if dist[x, y] == samples[-1]:
            continue
        for dx, dy in NEIGHBORS:
            nxt = (x + dx, y + dy)
            if nxt not in dist and grid[nxt[0] % w, nxt[1] % h] != "#":
                dist[nxt] = dist[x, y] + 1
                queue.append(nxt)

    # The reachable count grows quadratically per grid width, so three samples fix the polynomial
    a = [sum(d <= s and d % 2 == s % 2 for d in dist.values()) for s in samples]

    n = steps // w
    b0 = a[0]
    b1 = a[1] - a[0]
    b2 = a[2] - a[1]
    return b0 + b1 * n + (n * (n - 1) // 2) * (b2 - b1)
