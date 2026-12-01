from collections import defaultdict, deque
from math import lcm


def solve(data: str) -> tuple[int, int]:
    conjunctions: dict[str, dict[str, bool]] = {}
    flipflops: dict[str, bool] = {}
    graph: dict[str, list[str]] = {}

    for line in data.splitlines():
        src, dest_list = line.split(" -> ")
        match src[0]:
            case "%":
                src = src[1:]
                flipflops[src] = False
            case "&":
                src = src[1:]
                conjunctions[src] = {}
        graph[src] = dest_list.split(", ")
    for src, dests in graph.items():
        for dest in dests:
            if dest in conjunctions:
                conjunctions[dest][src] = False

    # rx fires once every subcycle feeding its single conjunction input has fired, so part 2 is their lcm
    inverse_graph: defaultdict[str, set[str]] = defaultdict(set)
    for src, dests in graph.items():
        for dest in dests:
            inverse_graph[dest].add(src)
    subcycle_roots: dict[str, int | None] = {node: None for node in inverse_graph[inverse_graph["rx"].pop()]}
    subcycle_lengths = []

    low_signals = 0
    high_signals = 0
    q: deque[tuple[str, str, bool]] = deque()
    for t in range(1, 1_000_000):
        q.append(("button", "broadcaster", False))
        while q:
            sender, node, state = q.popleft()
            if t <= 1000:
                if state:
                    high_signals += 1
                else:
                    low_signals += 1
            if not state and node in subcycle_roots:
                prev_t = subcycle_roots[node]
                if prev_t is not None:
                    subcycle_lengths.append(t - prev_t)
                    del subcycle_roots[node]
                    if not subcycle_roots:
                        return low_signals * high_signals, lcm(*subcycle_lengths)
                else:
                    subcycle_roots[node] = t
            if node in conjunctions:
                conjunctions[node][sender] = state
                state = not all(conjunctions[node].values())
            elif node in flipflops:
                if not state:
                    state = flipflops[node] = not flipflops[node]
                else:
                    continue
            for adj in graph.get(node, []):
                q.append((node, adj, state))

    raise ValueError("no cycle found")


def part_1(data: str) -> int:
    return solve(data)[0]


def part_2(data: str) -> int:
    return solve(data)[1]
