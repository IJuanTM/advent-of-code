from collections import defaultdict, deque


def part_1(data: str) -> int:
    sections = data.split("\n\n")
    total = 0

    for update in [list(map(int, line.split(","))) for line in sections[1].splitlines()]:
        positions = {page: idx for idx, page in enumerate(update)}

        if all(
            positions[x] < positions[y]
            for x, y in [tuple(map(int, line.split("|"))) for line in sections[0].splitlines()]
            if x in positions and y in positions
        ):
            total += update[len(update) // 2]

    return total


def part_2(data: str) -> int:
    sections = data.split("\n\n")
    rules = [tuple(map(int, line.split("|"))) for line in sections[0].splitlines()]
    reordered = 0

    for update in [list(map(int, line.split(","))) for line in sections[1].splitlines()]:
        positions = {page: idx for idx, page in enumerate(update)}

        if not all(positions[x] < positions[y] for x, y in rules if x in positions and y in positions):
            graph: defaultdict[int, set[int]] = defaultdict(set)
            indegree: defaultdict[int, int] = defaultdict(int)

            for x, y in rules:
                if x in update and y in update:
                    graph[x].add(y)
                    indegree[y] += 1

            queue = deque([page for page in update if indegree[page] == 0])
            sorted_update = []

            while queue:
                page = queue.popleft()
                sorted_update.append(page)

                for neighbor in graph[page]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            reordered += sorted_update[len(sorted_update) // 2]

    return reordered
