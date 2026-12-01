import networkx as nx

DIRS = [(0, 1), (0, -1), (1, 0), (-1, 0)]
SLOPES = [".><", ".<>", ".v^", ".^v"]

type Point = tuple[int, int]


def tadd(a: Point, b: Point) -> Point:
    return a[0] + b[0], a[1] + b[1]


def build_graphs(data: str) -> tuple[nx.DiGraph[Point], nx.Graph[Point], Point, Point]:
    lines = data.splitlines()
    grid = {(i, j): c for i, line in enumerate(lines) for j, c in enumerate(line)}
    start = (0, next(i for i, c in enumerate(lines[0]) if c == "."))
    end = (len(lines) - 1, next(i for i, c in enumerate(lines[-1]) if c == "."))

    visited = {start}
    stack = [(start, i) for i, di in enumerate(DIRS) if tadd(start, di) in grid and grid[tadd(start, di)] in ".<>^v"]
    directed: nx.DiGraph[Point] = nx.DiGraph()
    undirected: nx.Graph[Point] = nx.Graph()

    def open_neighbours(pos: Point) -> list[tuple[int, bool]]:
        return [
            (i, npos in visited)
            for i, di in enumerate(DIRS)
            for npos in [tadd(pos, di)]
            if npos in grid and grid[npos] != "#"
        ]

    while stack:
        junction, direction = stack.pop()
        prev, cpos, length = junction, tadd(junction, DIRS[direction]), 1
        visited.add(cpos)
        way = SLOPES[direction].index(grid[cpos])
        ndirs = open_neighbours(cpos)
        while len(ndirs) == 2:
            direction = next(di for di, _ in ndirs if prev != tadd(cpos, DIRS[di]))
            prev, cpos, length = cpos, tadd(cpos, DIRS[direction]), length + 1
            way |= SLOPES[direction].index(grid[cpos])
            visited.add(cpos)
            ndirs = open_neighbours(cpos)
        if way == 1:
            directed.add_edge(junction, cpos, cost=length)
        else:
            directed.add_edge(cpos, junction, cost=length)
        undirected.add_edge(junction, cpos, cost=length)

        stack.extend((cpos, di) for di, seen in ndirs if not seen)

    return directed, undirected, start, end


def longest_path(graph: nx.Graph[Point], start: Point, end: Point) -> int:
    index = {node: i for i, node in enumerate(graph.nodes)}
    adjacency = [[(index[m], graph[n][m]["cost"]) for m in graph[n]] for n in graph.nodes]
    # The junction before the end must step straight to it, any other route leaves the end unreachable
    ((last, end_cost),) = [(index[n], graph[n][end]["cost"]) for n in graph.nodes if end in graph[n]]

    def dfs(node: int, seen: int, dist: int) -> int:
        if node == last:
            return dist + end_cost
        best = -1
        for nxt, cost in adjacency[node]:
            if not seen >> nxt & 1:
                best = max(best, dfs(nxt, seen | 1 << nxt, dist + cost))
        return best

    return dfs(index[start], 1 << index[start], 0)


def part_1(data: str) -> int:
    directed, _, start, end = build_graphs(data)
    return longest_path(directed, start, end)


def part_2(data: str) -> int:
    _, undirected, start, end = build_graphs(data)
    return longest_path(undirected, start, end)
