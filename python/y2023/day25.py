import networkx as nx


def part_1(data: str) -> int:
    graph: nx.Graph[str] = nx.Graph()
    for line in data.splitlines():
        src, *dsts = line.replace(":", "").split()
        graph.add_edges_from(((src, dst) for dst in dsts), capacity=1)

    source, *others = graph.nodes
    for sink in others:
        cut, (side_a, side_b) = nx.minimum_cut(graph, source, sink)
        if cut == 3:
            return len(side_a) * len(side_b)
    raise ValueError("no 3-edge cut found")
