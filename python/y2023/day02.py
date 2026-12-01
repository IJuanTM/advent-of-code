def part_1(data: str) -> int:
    total = 0

    for game in data.splitlines():
        valid = True
        game_number, game = map(str.strip, game.split(":"))

        for cube_set in [s.strip() for s in game.split(";")]:
            red, green, blue = 0, 0, 0

            for cube in [cube.strip() for cube in cube_set.split(",")]:
                number, color = map(str.strip, cube.split(" "))

                if color == "red":
                    red += int(number)
                elif color == "green":
                    green += int(number)
                elif color == "blue":
                    blue += int(number)

            if red > 12 or green > 13 or blue > 14:
                valid = False
                break

        if valid:
            total += int(game_number.split(" ")[1])

    return total


def part_2(data: str) -> int:
    total = 0

    for game in data.splitlines():
        lowest_numbers = [0, 0, 0]

        for cube_set in [s.strip() for s in game.split(":")[1].strip().split(";")]:
            for cube in [cube.strip().split(" ") for cube in cube_set.split(",")]:
                color, number = cube[1], int(cube[0])

                if color == "red" and number > lowest_numbers[0]:
                    lowest_numbers[0] = number
                elif color == "green" and number > lowest_numbers[1]:
                    lowest_numbers[1] = number
                elif color == "blue" and number > lowest_numbers[2]:
                    lowest_numbers[2] = number

        total += lowest_numbers[0] * lowest_numbers[1] * lowest_numbers[2]

    return total
