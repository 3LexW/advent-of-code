import os
import re

def solve_puzzle_1(numbers: list[int], operators: list[str]) -> int:
    ans = 0
    questions = len(lines[0])

    for q in range(0, questions):
        q_numbers = [n[q] for n in numbers]
        operator = operators[q]

        q_ans = q_numbers[0]

        for n in range(1, len(q_numbers)):
            match operator:
                case '+':
                    q_ans += q_numbers[n]
                case '*':
                    q_ans *= q_numbers[n]
                case _:
                    raise Exception(f"Unknown operator: {operator}")
        ans += q_ans

    return ans
        

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [re.sub(r'\s+', ' ', line).split() for line in f.readlines()]
    numbers = [[int(x) for x in line] for line in lines[:-1]]
    operators = lines[-1]

print(f'Puzzle 1: {solve_puzzle_1(numbers, operators)}')