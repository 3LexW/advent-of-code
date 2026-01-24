import os
from pprint import pp

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

fresh_id_ranges = [[int(x) for x in line.split('-')] for line in lines[0: lines.index('')]]
available_ids = [int(x) for x in lines[lines.index('') + 1: ]]

def solve_puzzle_1(fresh_id_ranges: list[list[int]], available_ids: list[int]) -> int:
    ans = 0
    for available_id in available_ids:
        for left, right in fresh_id_ranges:
            if left <= available_id <= right:
                ans += 1
                break
    
    return ans

def solve_puzzle_2(fresh_id_ranges: list[list[int]]) -> int:
    ans = 0

    sorted_ranges = sorted(fresh_id_ranges, key = lambda x: (x[0], x[1]))
    # pp(sorted_ranges)
    pointer = 1
    left, right = sorted_ranges[0]

    while pointer < len(sorted_ranges):
        check_left, check_right = sorted_ranges[pointer]
        if check_left > right:
            ans += right - left + 1
            left, right = sorted_ranges[pointer]
            continue
        else:
            right = max(right, check_right)
        pointer += 1

    ans += right - left + 1
    return ans


print(f'Puzzle 1: {solve_puzzle_1(fresh_id_ranges, available_ids)}')
print(f'Puzzle 2: {solve_puzzle_2(fresh_id_ranges)}')