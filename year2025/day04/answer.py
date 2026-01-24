import os
from pprint import pp
from copy import deepcopy

shifts = [
    (-1, -1),
    (-1, 0),
    (-1, 1),
    (0, -1),
    (0, 1),
    (1, -1),
    (1, 0),
    (1, 1)
]

def solve_puzzle(grid: list[str]) -> tuple[int, list[str]]:
    ans = 0
    new_grid = deepcopy(grid)

    row_cnt = len(grid)
    col_cnt = len(grid[0])

    for row in range(0, row_cnt):
        for col in range(0, col_cnt):
            if grid[row][col] == '.':
                continue
            paper_count = 0
            for (row_shift, col_shift) in shifts:
                check_row, check_col = row + row_shift, col + col_shift
                if check_row < 0 or check_row >= row_cnt or check_col < 0 or check_col >= col_cnt:
                    continue
                if grid[check_row][check_col] == '@':
                    paper_count += 1
            
            if paper_count < 4:
                ans += 1
                new_grid[row] = f'{new_grid[row][0: col]}.{new_grid[row][col + 1: ]}'

    return ans, new_grid

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    grid = [line.strip() for line in f.readlines()]

print(f'Puzzle 1: {solve_puzzle(grid)[0]}')

puzzle2 = 0
paper_removed, new_grid = solve_puzzle(grid)
while paper_removed != 0:
    puzzle2 += paper_removed
    paper_removed, new_grid = solve_puzzle(new_grid)

print(f'Puzzle 2: {puzzle2}')
