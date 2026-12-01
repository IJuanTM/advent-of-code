import argparse
import importlib
import sys
import time
import traceback
from collections.abc import Callable
from functools import cache
from pathlib import Path
from typing import Literal

from aocd.exceptions import AocdError
from aocd.models import Puzzle, User, default_user
from aocd.post import submit as submit_answer
from aocd.utils import http

PYTHON_ROOT = Path(__file__).resolve().parent
INPUTS = PYTHON_ROOT.parent / "inputs"
REQUEST_INTERVAL = 3.0
PARTS: tuple[tuple[Literal["a", "b"], str], ...] = (("a", "part_1"), ("b", "part_2"))

TEMPLATE = """\
def parse(data: str) -> list[str]:
    return data.splitlines()


def part_1(data: str) -> int:
    raise NotImplementedError


def part_2(data: str) -> int:
    raise NotImplementedError
"""

type Answer = int | str


def spaced[**P, R](request: Callable[P, R]) -> Callable[P, R]:
    last = 0.0

    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        nonlocal last
        time.sleep(max(0.0, last + REQUEST_INTERVAL - time.monotonic()))
        last = time.monotonic()
        return request(*args, **kwargs)

    return wrapper


# aocd only slows down once over the limit; AoC's author asked for about one request every few seconds (aocd #59)
http.get = spaced(http.get)  # type: ignore[method-assign]
http.post = spaced(http.post)  # type: ignore[method-assign]


def solution_path(year: int, day: int) -> Path:
    return PYTHON_ROOT / f"y{year}" / f"day{day:02d}.py"


@cache
def user() -> User | None:
    try:
        return default_user()
    except AocdError:
        print("Answers will not be checked or submitted until the token is set\n", file=sys.stderr)
        return None


def puzzle(year: int, day: int) -> Puzzle | None:
    u = user()
    return None if u is None else Puzzle(year, day, user=u)


def load_input(year: int, day: int) -> str:
    path = INPUTS / str(year) / f"day{day:02d}.txt"
    if not path.exists():
        p = puzzle(year, day)
        if p is None:
            sys.exit(f"No input at {path} and no aocd token to fetch it")
        try:
            data = p.input_data
        except AocdError as e:
            sys.exit(f"Could not fetch input for {year} day {day}: {e}")
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data + "\n", encoding="utf-8", newline="\n")
    return path.read_text(encoding="utf-8")


def known_answer(p: Puzzle | None, part: str) -> str | None:
    if p is None:
        return None
    try:
        return getattr(p, f"answer_{part}") or None
    except AocdError, AttributeError:
        return None


def verdict(result: Answer, expected: str | None) -> str:
    if expected is None:
        return "?"
    return "ok" if str(result) == expected else f"WRONG, expected {expected}"


def run_day(year: int, day: int, submit: bool = False) -> bool:
    module = importlib.import_module(f"y{year}.day{day:02d}")
    data = load_input(year, day)
    p = puzzle(year, day)
    all_ok = True

    print(f"{year} day {day}")
    for part, name in PARTS:
        func: Callable[[str], Answer | None] | None = getattr(module, name, None)
        if func is None:
            continue
        start = time.perf_counter()
        try:
            result = func(data)
        except NotImplementedError:
            print(f"  {name}  not implemented")
            continue
        elapsed = time.perf_counter() - start
        if result is None:
            print(f"  {name}  no answer {elapsed:8.3f}s")
            all_ok = False
            continue
        expected = known_answer(p, part)
        status = verdict(result, expected)
        all_ok &= status in ("ok", "?")
        print(f"  {name}  {result!s:<24} {elapsed:8.3f}s  {status}")
        if submit and p is not None and expected is None:
            submit_answer(result, part=part, day=day, year=year, reopen=False)
            if not known_answer(p, part):
                break
    return all_ok


def run_year(year: int) -> bool:
    days = sorted(int(f.stem.removeprefix("day")) for f in (PYTHON_ROOT / f"y{year}").glob("day*.py"))
    if not days:
        sys.exit(f"No solutions for {year}")
    failed = []
    for day in days:
        try:
            ok = run_day(year, day)
        except Exception:  # noqa: BLE001
            traceback.print_exc()
            ok = False
        if not ok:
            failed.append(day)
    print(f"\n{len(days) - len(failed)}/{len(days)} days ok" + (f", failed: {failed}" if failed else ""))
    return not failed


def new_day(year: int, day: int) -> None:
    load_input(year, day)
    print(f"Input in inputs/{year}/day{day:02d}.txt")
    path = solution_path(year, day)
    if path.exists():
        print(f"{path.relative_to(PYTHON_ROOT)} already exists")
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(TEMPLATE, encoding="utf-8", newline="\n")
        print(f"Created {path.relative_to(PYTHON_ROOT)}")


def main() -> None:
    if sys.argv[1:2] == ["new"]:
        new_parser = argparse.ArgumentParser(
            prog="aoc.py new", description="Create a solution file and fetch its input"
        )
        new_parser.add_argument("year", type=int)
        new_parser.add_argument("day", type=int)
        args = new_parser.parse_args(sys.argv[2:])
        new_day(args.year, args.day)
        return

    parser = argparse.ArgumentParser(
        prog="aoc.py", description="Run solutions; use 'aoc.py new YEAR DAY' to start a day"
    )
    parser.add_argument("year", type=int)
    parser.add_argument("day", type=int, nargs="?", help="omit to run the whole year")
    parser.add_argument("--submit", action="store_true", help="submit answers not yet accepted")
    args = parser.parse_args()

    if args.day is None:
        if args.submit:
            parser.error("--submit needs a day")
        ok = run_year(args.year)
    else:
        if not solution_path(args.year, args.day).exists():
            sys.exit(
                f"No solution for {args.year} day {args.day}, create it with: uv run aoc.py new {args.year} {args.day}"
            )
        ok = run_day(args.year, args.day, submit=args.submit)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
