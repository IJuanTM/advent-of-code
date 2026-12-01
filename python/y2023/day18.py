def shoelace(steps: list[tuple[int, int]]) -> int:
    position, area_a, area_b, total_distance = 0 + 0j, 0.0, 0.0, 0
    for direction, distance in steps:
        new_position = position + distance * (1j, 1, -1j, -1)[direction]
        area_a += position.real * new_position.imag
        area_b += position.imag * new_position.real
        total_distance += distance
        position = new_position
    return int((abs(area_a - area_b) / 2) + (total_distance / 2) + 1)


def part_1(data: str) -> int:
    plan = [line.split() for line in data.splitlines()]
    return shoelace([("RDLU".index(direction), int(distance)) for direction, distance, _ in plan])


def part_2(data: str) -> int:
    plan = [line.split() for line in data.splitlines()]
    return shoelace([(int(hex_string[-2]), int(hex_string[2:-2], base=16)) for _, _, hex_string in plan])
