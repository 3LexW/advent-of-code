# Advent of Code

My solutions to [Advent of Code](https://adventofcode.com/) puzzles, written in Python.

## Structure

```
yearYYYY/
  dayDD/
    answer.py     # solution, prints the answers
    input.txt     # puzzle input
    puzzle1.md    # part 1 description
    puzzle2.md    # part 2 description
```

Some older days (mostly 2022) instead have separate `puzzle1/` and `puzzle2/` folders, with a `shared.py` for common code.

## Running a solution

Each `answer.py` reads the `input.txt` next to it, so you can run it from any directory:

```sh
python3 year2026/day04/answer.py
```

## Starting a new day

```sh
python3 folder_create.py
```

The script asks for the year and day, then creates `yearYYYY/dayDD/` with an empty `answer.py`, `input.txt`, `puzzle1.md` and `puzzle2.md`.
