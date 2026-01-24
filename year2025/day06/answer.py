import os
import re
from pprint import pp

def solve_puzzle_1(numbers: list[int], operators: list[str]) -> int:
    ans = 0
    questions = len(numbers[0])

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

def solve_puzzle_2(numbers: list[int], operators: list[str]) -> int:
    ans = 0
    questions = len(operators)

    for q in range(0, questions):
        q_numbers = numbers[q]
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

def split_vertial_questions(lines: list[str]) -> list[list[str]]:
    result = []
    left_pointer = 0
    right_pointer = 1

    while right_pointer < len(lines[0]):
        col_chars = [line[right_pointer] for line in lines]
        if len(set(col_chars)) == 1 and col_chars[0] == ' ':
            # Col is all space, then we have a question
            result.append([line[left_pointer : right_pointer] for line in lines])
            left_pointer = right_pointer + 1
        right_pointer += 1

    result.append([line[left_pointer: ] for line in lines])
    return result

def process_vertial_questions(questions: list[list[str]]):
    numbers_matrix = questions[:-1]
    operator = questions[-1][0]

    numbers = []
    for col in range(len(numbers_matrix[0]) - 1, -1, -1):
        number = int("".join([line[col] for line in numbers_matrix]))
        numbers.append(number)
    return numbers, operator
        

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [re.sub(r'\s+', ' ', line).split() for line in f.readlines()]
    numbers = [[int(x) for x in line] for line in lines[:-1]]
    operators = lines[-1]

# print(numbers, operators)
print(f'Puzzle 1: {solve_puzzle_1(numbers, operators)}')

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    questions = split_vertial_questions([line.replace('\n', '') for line in f.readlines()])

numbers = []
operators = []
for question in questions:
    number, operator = process_vertial_questions(question)
    numbers.append(number)
    operators.append(operator)

# print(numbers, operators)
print(f'Puzzle 2: {solve_puzzle_2(numbers, operators)}')
