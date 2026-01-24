import os

def solve_puzzle1(line: str) -> int:
    left_pointer = 0
    left = int(line[left_pointer])
    for pointer in range(1, len(line) - 1):
        if int(line[pointer]) > left:
            left_pointer = pointer
            left = int(line[left_pointer])
    
    right_pointer = left_pointer + 1
    right = int(line[right_pointer])
    for pointer in range(right_pointer, len(line)):
        if int(line[pointer]) > right:
            right_pointer = pointer
            right = int(line[right_pointer])

    # print(left, right)
    return left * 10 + right

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [x.strip() for x in f.readlines()]

puzzle1 = 0
for line in lines:
    puzzle1 += solve_puzzle1(line)

print(f'Puzzle 1: {puzzle1}')
