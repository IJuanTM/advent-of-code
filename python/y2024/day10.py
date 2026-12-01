from collections import deque


def parse(data: str) -> list[list[int]]:
    return [list(map(int, line.strip())) for line in data.splitlines()]


def part_1(data: str) -> int:
    grid = parse(data)
    score = 0
    for start in [(r, c) for r, row in enumerate(grid) for c, val in enumerate(row) if val == 0]:
        visited, queue = {start}, deque([start])
        trails = set()

        while queue:
            r, c = queue.popleft()

            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < len(grid)
                    and 0 <= nc < len(grid[0])
                    and (nr, nc) not in visited
                    and grid[nr][nc] == grid[r][c] + 1
                ):
                    queue.append((nr, nc))
                    visited.add((nr, nc))

                    if grid[nr][nc] == 9:
                        trails.add((nr, nc))

        score += len(trails)

    return score


def part_2(data: str) -> int:
    grid = parse(data)
    rating = 0
    for start in [(r, c) for r, row in enumerate(grid) for c, val in enumerate(row) if val == 0]:
        queue = deque([(start, [start])])
        trails = set()

        while queue:
            (r, c), path = queue.popleft()

            for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < len(grid)
                    and 0 <= nc < len(grid[0])
                    and (nr, nc) not in path
                    and grid[nr][nc] == grid[r][c] + 1
                ):
                    new_path = [*path, (nr, nc)]
                    queue.append(((nr, nc), new_path))

                    if grid[nr][nc] == 9:
                        trails.add(tuple(new_path))

        rating += len(trails)

    return rating
