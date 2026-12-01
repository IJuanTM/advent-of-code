from functools import cache

type Brick = tuple[tuple[int, int, int], ...]


@cache
def solve(data: str) -> tuple[int, int]:
    grid: dict[tuple[int, int, int], Brick] = {}
    bricks_down: dict[Brick, set[Brick]] = {}
    bricks_up: dict[Brick, set[Brick]] = {}
    bricks = []
    p1 = p2 = 0
    snapshot = [[[*map(int, y.split(","))] for y in x.split("~")] for x in data.splitlines()]

    for raw in sorted(snapshot, key=lambda x: min([x[0][2], x[1][2]])):
        xs, ys, zs = [list(range(*((b := sorted([raw[0][a], raw[1][a]]))[0], b[1] + 1))) for a in range(3)]
        while zs[0] > 1 and not any((a, b, c - 1) in grid for a in xs for b in ys for c in zs):
            zs = [zs[0] - 1] + zs[:-1]
        bricks.append(brick := tuple(sorted({(a, b, c) for a in xs for b in ys for c in zs})))
        bricks_down[brick] = set()
        minz = min(cube[2] for cube in brick)
        for x, y, z in brick:
            grid[x, y, z] = brick
            if z == minz and (x, y, z - 1) in grid:
                down_brick = grid[x, y, z - 1]
                bricks_down[brick].add(down_brick)
                bricks_up[down_brick] = bricks_up.get(down_brick, set()) | {brick}

    for brick in bricks:
        if not (up := bricks_up.get(brick, set())) or all(len(bricks_down.get(x, set())) > 1 for x in up):
            p1 += 1
        queue = [brick]
        falling_bricks = {brick}
        while queue:
            current = queue.pop()
            for nxt in bricks_up.get(current, set()):
                if nxt not in falling_bricks and not bricks_down[nxt] - falling_bricks:
                    falling_bricks.add(nxt)
                    queue.append(nxt)
        p2 += len(falling_bricks - {brick})

    return p1, p2


def part_1(data: str) -> int:
    return solve(data)[0]


def part_2(data: str) -> int:
    return solve(data)[1]
