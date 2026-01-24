import os

def solve_puzzle(line: str, digits: int) -> int:
    largest = int(line[0: digits])
    for next_digit in line[digits: ]:
        for give_up_digit in range(0, digits):
            new_value = f'{str(largest)[:give_up_digit]}{str(largest)[give_up_digit + 1: ]}{next_digit}'
            if int(new_value) > largest:
                largest = int(new_value)
                break
    return largest

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [x.strip() for x in f.readlines()]

puzzle1 = 0
puzzle2 = 0

for line in lines:
    puzzle1 += solve_puzzle(line, 2)
    puzzle2 += solve_puzzle(line, 12)

print(f'Puzzle 1: {puzzle1}')
print(f'Puzzle 2: {puzzle2}')
