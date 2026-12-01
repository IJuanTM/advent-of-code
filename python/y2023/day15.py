def hash_value(value: str) -> int:
    cur_value = 0
    for char in value:
        cur_value = (cur_value + ord(char)) * 17 % 256
    return cur_value


def part_1(data: str) -> int:
    return sum(hash_value(instruction) for instruction in data.strip().split(","))


def part_2(data: str) -> int:
    boxes: list[dict[str, int]] = [{} for _ in range(256)]
    for instruction in data.strip().split(","):
        if "-" in instruction:
            label = instruction.split("-")[0]
            boxes[hash_value(label)].pop(label, -1)
        else:
            label, number = instruction.split("=")
            boxes[hash_value(label)][label] = int(number)

    return sum(
        (box_index + 1) * (lens_index + 1) * v
        for box_index, box in enumerate(boxes)
        for lens_index, v in enumerate(box.values())
    )
