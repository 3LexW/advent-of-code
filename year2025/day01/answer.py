import os
import math

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

pointer = 50
puzzle1 = 0
puzzle2 = 0

for line in lines:
    direction, points = line[0], int(line[1: ])
    from_pointer = pointer
    puzzle2 += abs(math.floor(points / 100)) # L101 = L1, with one hit, L201 = L1 with 2 hits
    points %= 100

    match direction:
        case 'L':
            pointer -= points
        case 'R':
            pointer += points
        case _:
            raise Exception('Unknown direction')

    if from_pointer * pointer < 0:
        puzzle2 += 1          # It passed the 0 point. e.g. 50 + L51 = -1

    if pointer > 100:
        puzzle2 += 1          # It passed the 0 point. e.g. 50 + R51 = 101

    pointer %= 100

    if pointer == 0:
        puzzle1 += 1          # Exact hit, which is puzzle 1's require condition

        # Prevent start from 0, end with 0, and make double hit, 0 + L100 (= L0) = 0, the hit is count by the /100 calculation already
        if from_pointer != 0: 
            puzzle2 += 1

    # print(f"Dial rotated {direction}{points}: Now it hit '0' {puzzle2} time(s). Now at {pointer}")

print(f'Puzzle 1: {puzzle1}')
print(f'Puzzle 2: {puzzle2}')