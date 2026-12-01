from collections import defaultdict


def part_1(data: str) -> int:
    neighbours: defaultdict[str, set[str]] = defaultdict(set)
    for line in data.splitlines():
        a, b = line.strip().split("-")
        neighbours[a].add(b)
        neighbours[b].add(a)

    return sum(
        "t" in (a + b + c)[::2]
        for a in neighbours
        for b in neighbours[a]
        if b > a
        for c in neighbours[a] & neighbours[b]
        if c > b
    )


def part_2(data: str) -> str:
    lines = data.splitlines()
    computers: set[str] = set()
    connections: set[tuple[str, str]] = set()
    for line in lines:
        a, b = line.strip().split("-")
        computers.update([a, b])
        connections.update([(a, b), (b, a)])

    networks = [{c} for c in computers]
    for network in networks:
        for computer in computers:
            if all((computer, connected) in connections for connected in network):
                network.add(computer)

    largest: set[str] = max(networks, key=len)
    return ",".join(sorted(largest))
