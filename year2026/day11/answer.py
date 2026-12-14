import os
import re

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [l.strip() for l in f.readlines()]

def check_if(acc: int, sign: str, check_value: int) -> bool:
    match sign:
        case '<':
            return acc < check_value
        case '>':
            return acc > check_value
        case _:
            return None

def cal(formula: str, acc_val: int):
    return eval(formula.replace('acc', str(acc_val)))

acc = 2026
match_regex = r"acc = (-?[0-9]*|acc) (\+|-) (acc|-?[0-9]*) *(if acc (>|<) (-?[0-9]*))?"

for line in lines:
    (left, sign, right, has_if, if_sign, if_check_value) = re.match(match_regex, line).groups()

    if has_if is None or (has_if and check_if(acc, if_sign, int(if_check_value))):
        acc = cal(''.join([left, sign, right]), acc)

print("Puzzle 1:", acc)