def parse(data: str) -> list[str]:
    return data.split("\n\n")


def part_1(data: str) -> int:
    lines = parse(data)
    items = [{i for i, c in enumerate(item) if c == "#"} for item in lines]
    return sum(not k & l for k in items for l in items) // 2
