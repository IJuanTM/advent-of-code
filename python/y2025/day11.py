def parse(data: str) -> list[str]:
    return [line.strip() for line in data.splitlines()]


def part_1(data: str) -> int:
    lines = parse(data)
    graph = {}
    for line in lines:
        device, outputs = line.split(": ")
        graph[device] = outputs.split()

    memo: dict[str, int] = {}

    def count_paths(current: str) -> int:
        if current == "out":
            return 1
        if current not in graph:
            return 0
        if current in memo:
            return memo[current]

        total = sum(count_paths(next_device) for next_device in graph[current])
        memo[current] = total
        return total

    return count_paths("you")


def part_2(data: str) -> int:
    lines = parse(data)
    graph = {}
    for line in lines:
        device, outputs = line.split(": ")
        graph[device] = outputs.split()

    memo: dict[tuple[str, tuple[str, ...]], int] = {}

    def count_paths(current: str, visited_required: tuple[str, ...]) -> int:
        if current == "out":
            return 1 if visited_required == ("dac", "fft") else 0
        if current not in graph:
            return 0

        state = (current, visited_required)
        if state in memo:
            return memo[state]

        new_visited = visited_required
        if current in ("dac", "fft") and current not in visited_required:
            new_visited = tuple(sorted(visited_required + (current,)))

        total = sum(count_paths(next_device, new_visited) for next_device in graph[current])
        memo[state] = total
        return total

    return count_paths("svr", ())
