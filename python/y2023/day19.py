type Workflows = dict[str, list[tuple[str, str, int, str]]]


def parse(data: str) -> tuple[Workflows, list[str]]:
    rules, parts = data.split("\n\n")
    wf: Workflows = {}

    for rule in rules.splitlines():
        name, rest = rule.strip().split("{")
        wf[name] = []

        for step in rest.split("}")[0].split(","):
            if ":" not in step:
                wf[name].append(("", "ALWAYS", 0, step))
                break

            condition, dest = step.split(":")
            wf[name].append((condition[0], condition[1], int(condition[2:]), dest))

    return wf, [part.strip() for part in parts.splitlines()]


def part_1(data: str) -> int:
    wf, parts = parse(data)
    total = 0

    for part in parts:
        name = "in"
        vals = dict(x.split("=") for x in part[1:-1].split(","))
        pos = 0

        while name not in ["A", "R"]:
            p, op, v, dest = wf[name][pos]

            if op == "ALWAYS":
                name = dest
                pos = 0
            elif op == ">":
                if int(vals[p]) > v:
                    name = dest
                    pos = 0
                else:
                    pos += 1
            elif op == "<":
                if int(vals[p]) < v:
                    name = dest
                    pos = 0
                else:
                    pos += 1

        if name == "A":
            total += sum(map(int, vals.values()))

    return total


def part_2(data: str) -> int:
    wf, _ = parse(data)

    def possibilities(name: str, incoming: dict[str, set[int]]) -> int:
        if name == "R":
            return 0
        if name == "A":
            return len(incoming["x"]) * len(incoming["m"]) * len(incoming["a"]) * len(incoming["s"])

        total = 0
        range_left = {k: set(v) for k, v in incoming.items()}

        for p, op, v, dest in wf[name]:
            if op == "ALWAYS":
                total += possibilities(dest, range_left)
                break
            rng = range(v + 1, 4001) if op == ">" else range(1, v)

            sending = {}
            for sk, sv in range_left.items():
                if sk != p:
                    sending[sk] = sv
                else:
                    sending[sk] = set()
                    for i in rng:
                        if i in sv:
                            sv.remove(i)
                            sending[sk].add(i)

            total += possibilities(dest, sending)

        return total

    all_range = set(range(1, 4001))
    return possibilities("in", {"x": all_range, "m": all_range, "a": all_range, "s": all_range})
