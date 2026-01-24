import os

def puzzle_1_invalid(i: int):
    id = str(i)
    if len(id) % 2 != 0:
        return False
        
    left, right = id[0: len(id) // 2], id[len(id) // 2:] 
    if left == right:
        return True
    
    return False


def puzzle_2_invalid(i: int):
    id = str(i)
    id_length = len(id)
    for repetitive_length in range(1, id_length // 2 + 1):
        pattern = id[: repetitive_length]
        replaced = id.replace(pattern, '')
        if len(replaced) == 0:
            return True
    return False


with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [x.split('-') for x in f.readline().split(',')]

puzzle1 = 0
puzzle2 = 0

for id_from, id_to in lines:
    for i in range(int(id_from), int(id_to) + 1):
        if puzzle_1_invalid(i):
            puzzle1 += i
        if puzzle_2_invalid(i):
            puzzle2 += i

print(f'Puzzle 1: {puzzle1}')
print(f'Puzzle 2: {puzzle2}')