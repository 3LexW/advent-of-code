import os

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

pointer = 50
puzzle1 = 0

for line in lines:
    direction, points = line[0], int(line[1: ])
    from_pointer = pointer

    match direction:
        case 'L':
            pointer -= points
        case 'R':
            pointer += points
        case _:
            raise Exception('Unknown direction')
    
    pointer %= 100

    if pointer == 0:
        puzzle1 += 1

print(f'Puzzle 1: {puzzle1}')