import z3


def parse(data: str) -> list[str]:
    return [line.strip() for line in data.splitlines()]


def part_1(data: str) -> int:
    lines = parse(data)
    total = 0

    for line in lines:
        lights_part = line.split("[")[1].split("]")[0]
        target = [1 if c == "#" else 0 for c in lights_part]
        n = len(target)

        buttons_part = line.split("]")[1].split("{")[0].strip()
        buttons = []
        i = 0
        while i < len(buttons_part):
            if buttons_part[i] == "(":
                j = i + 1
                while buttons_part[j] != ")":
                    j += 1
                button = [int(x) for x in buttons_part[i + 1 : j].split(",")]
                buttons.append(button)
                i = j + 1
            else:
                i += 1

        min_presses = float("inf")

        for mask in range(1 << len(buttons)):
            state = [0] * n
            presses = 0

            for i in range(len(buttons)):
                if mask & (1 << i):
                    presses += 1
                    for light in buttons[i]:
                        state[light] ^= 1

            if state == target:
                min_presses = min(min_presses, presses)

        total += int(min_presses)

    return total


def part_2(data: str) -> int:
    lines = parse(data)
    total = 0

    for line in lines:
        joltage_part = line.split("{")[1].split("}")[0]
        target = [int(x) for x in joltage_part.split(",")]

        buttons_part = line.split("]")[1].split("{")[0].strip()
        buttons = []
        i = 0
        while i < len(buttons_part):
            if buttons_part[i] == "(":
                j = i + 1
                while buttons_part[j] != ")":
                    j += 1
                button = [int(x) for x in buttons_part[i + 1 : j].split(",")]
                buttons.append(button)
                i = j + 1
            else:
                i += 1

        presses = [z3.Int(f"p{i}") for i in range(len(buttons))]
        optimizer = z3.Optimize()

        for counter_idx, target_val in enumerate(target):
            optimizer.add(
                z3.Sum([presses[b_idx] for b_idx, button in enumerate(buttons) if counter_idx in button]) == target_val
            )

        optimizer.add([p >= 0 for p in presses])
        optimizer.minimize(z3.Sum(presses))
        optimizer.check()

        model = optimizer.model()
        total += sum(model[v].as_long() for v in presses)

    return total
