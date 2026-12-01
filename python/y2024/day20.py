from collections import deque

import numpy as np


def count_cheats(data: str, max_cheat: int, min_saving: int = 100) -> int:
    grid = {(i, j) for i, row in enumerate(data.splitlines()) for j, c in enumerate(row) if c != "#"}
    start = next((i, j) for i, row in enumerate(data.splitlines()) for j, c in enumerate(row) if c == "S")

    path = [start]
    seen = {start}
    queue = deque([start])
    while queue:
        x, y = queue.popleft()
        for nxt in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if nxt in grid and nxt not in seen:
                seen.add(nxt)
                path.append(nxt)
                queue.append(nxt)

    # The track has no branches, so BFS order is path order and index equals distance from start
    xs, ys = np.array(path).T
    count = 0
    for i in range(len(path) - min_saving):
        j = i + min_saving
        cheat = np.abs(xs[j:] - xs[i]) + np.abs(ys[j:] - ys[i])
        saving = np.arange(min_saving, len(path) - i) - cheat
        count += int(np.count_nonzero((cheat <= max_cheat) & (saving >= min_saving)))
    return count


def part_1(data: str) -> int:
    return count_cheats(data, 2)


def part_2(data: str) -> int:
    return count_cheats(data, 20)
