import numpy as np


def parse(data: str) -> tuple[list[int], dict[str, list[str]]]:
    first, _, *rest = data.splitlines()
    instructions = [1 if char == "R" else 0 for char in first.strip()]
    maps = {
        line[0]: line[1:]
        for line in [
            line.strip().replace("=", "").replace("(", "").replace(")", "").replace(",", "").split() for line in rest
        ]
    }
    return instructions, maps


def steps_to_z(start: str, instructions: list[int], maps: dict[str, list[str]]) -> int:
    cur = start
    i = 0
    for i in range(1000000):
        cur = maps[cur][instructions[i % len(instructions)]]
        if cur[2] == "Z":
            break
    return i + 1


def part_1(data: str) -> int:
    instructions, maps = parse(data)
    return steps_to_z("AAA", instructions, maps)


def part_2(data: str) -> int:
    instructions, maps = parse(data)
    steps = [steps_to_z(c, instructions, maps) for c in maps if c[2] == "A"]
    return int(np.lcm.reduce(np.array(steps, dtype=np.int64)))
