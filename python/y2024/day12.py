def parse(data: str) -> list[str]:
    return data.strip().split("\n")


def part_1(data: str) -> int:
    lines = parse(data)
    a, b = len(lines), len(lines[0])
    graph = {i + j * 1j: c for i, r in enumerate(lines) for j, c in enumerate(r)}

    for i in range(-1, a + 1):
        graph[i - 1 * 1j] = graph[i + b * 1j] = "#"
    for j in range(-1, b + 1):
        graph[-1 + j * 1j] = graph[a + j * 1j] = "#"

    visited = set()
    total = 0

    for node, plant in graph.items():
        if node not in visited and plant != "#":
            stack = [node]
            area, perimeter = 0, 0

            while stack:
                current = stack.pop()

                if current in visited:
                    continue

                visited.add(current)
                area += 1

                for d in (1, -1, 1j, -1j):
                    neighbor = current + d

                    if graph[neighbor] == plant:
                        if neighbor not in visited:
                            stack.append(neighbor)
                    else:
                        perimeter += 1

            total += area * perimeter

    return total


def part_2(data: str) -> int:
    lines = parse(data)
    a, b = len(lines), len(lines[0])
    graph = {i + j * 1j: c for i, r in enumerate(lines) for j, c in enumerate(r)}

    for i in range(-1, a + 1):
        graph[i - 1 * 1j] = graph[i + b * 1j] = "#"
    for j in range(-1, b + 1):
        graph[-1 + j * 1j] = graph[a + j * 1j] = "#"

    visited = set()
    total = 0

    for node, plant in graph.items():
        if node not in visited and plant != "#":
            stack: list[tuple[complex, complex]] = [(node, 1)]
            area, perimeter, sides = 0, 0, 0

            while stack:
                current, direction = stack.pop()

                if graph[current] != plant:
                    if graph[current + direction * 1j] == plant or graph[current - direction + direction * 1j] != plant:
                        perimeter += 1
                        sides += 1
                    else:
                        perimeter += 1
                    continue

                if current in visited:
                    continue

                visited.add(current)
                area += 1

                for d in (1, -1, 1j, -1j):
                    stack.append((current + d, d))

            total += area * sides

    return total
