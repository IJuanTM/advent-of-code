from operator import and_, or_, xor

AND, OR, XOR = and_, or_, xor


def part_1(data: str) -> int:
    lines = data.splitlines()
    for line in lines:
        parts = line.split()

        if len(parts) == 5:
            a, x, b, _, c = parts
            exec(f"{c} = lambda: {x}({a}(), {b}())", globals())  # noqa: S102
        else:
            exec(line.replace(":", "= lambda:"), globals())  # noqa: S102

    return sum(eval(f"z{i:02}() << {i}") for i in range(46))


def part_2(data: str) -> str:
    lines = data.splitlines()
    new_lines = [l.split() for l in lines if "->" in l]

    r = lambda c, y: any(y == x and c in (a, b) for a, x, b, _, _ in new_lines)

    result = sorted(
        c
        for a, x, b, _, c in new_lines
        if x == "XOR"
        and all(d[0] not in "xyz" for d in (a, b, c))
        or x == "AND"
        and not "x00" in (a, b)
        and r(c, "XOR")
        or x == "XOR"
        and not "x00" in (a, b)
        and r(c, "OR")
        or x != "XOR"
        and c[0] == "z"
        and c != "z45"
    )

    return ",".join(result)
