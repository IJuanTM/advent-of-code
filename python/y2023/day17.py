from heapq import heapify, heappop, heappush

type Point = tuple[int, int]


def neighbours(x: int, y: int) -> tuple[Point, Point, Point, Point]:
    return (x + 1, y), (x, y + 1), (x - 1, y), (x, y - 1)


def find_end(data: str, min_stop: int, min_turn: int, max_straight: int) -> int:
    lines = data.splitlines()
    grid = {(x, y): int(lines[y][x]) for x in range(len(lines[0])) for y in range(len(lines))}
    end = (len(lines[0]) - 1, len(lines) - 1)

    heapify(queue := [(0, 0, 0, (0, 0)), (0, 0, 1, (0, 0))])
    best: dict[tuple[Point, int, int], int] = {}
    while queue:
        loss, chain, direction, current = heappop(queue)
        if (key := (current, direction, chain)) in best and best[key] <= loss:
            continue
        if current == end and chain >= min_stop:
            return loss
        best[key] = loss
        adjacent = neighbours(*current)
        for e, d in enumerate([(direction - 1) % 4, direction, (direction + 1) % 4]):
            if [chain < min_turn, chain == max_straight][e % 2]:
                continue
            next_chain = [1, chain + 1][e % 2]
            if (neighbour := adjacent[d]) in grid and best.get((neighbour, d, next_chain), loss + 1) > loss:
                heappush(queue, (loss + grid[neighbour], next_chain, d, neighbour))

    raise ValueError("end not reachable")


def part_1(data: str) -> int:
    return find_end(data, 0, 0, 3)


def part_2(data: str) -> int:
    return find_end(data, 4, 4, 10)
