# Advent of Code

In this repository I will post my solutions to the Advent of Code questions. I do them for fun and try to complete as much of them as possible!

I started in 2023 and will try to do them every year from now. I will probably mostly use Python as I think this is a good language to do these kinds of quick challenges in.

## Layout

| Path      | Contents                                                  |
| --------- | --------------------------------------------------------- |
| `inputs/` | Puzzle inputs per year, shared by all languages (ignored) |
| `python/` | Python solutions per year and the `aoc.py` runner         |
| `csharp/` | C# solutions                                              |

## Python

Requires [uv](https://docs.astral.sh/uv/). Inputs are downloaded with [advent-of-code-data](https://github.com/wimglenn/advent-of-code-data), which needs your session cookie in `~/.config/aocd/token`.

```sh
cd python
uv sync
uv run aoc.py new 2026 1        # create y2026/day01.py and fetch the input
uv run aoc.py 2026 1            # run a day and check it against known answers
uv run aoc.py 2026 1 --submit   # submit answers that are not solved yet
uv run aoc.py 2026              # run a whole year
```

Each solution defines `part_1(data: str)` and `part_2(data: str)`.

## Results

| Year | Stars |
| ---- | ----- |
| 2023 | 50/50 |
| 2024 | 50/50 |
| 2025 | 24/24 |
| 2026 | 0/24  |
