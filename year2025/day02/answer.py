import os

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [x.split('-') for x in f.readline().split(',')]

puzzle1 = 0

for id_from, id_to in lines:
    for i in range(int(id_from), int(id_to) + 1):
        id = str(i)
        if len(id) % 2 != 0:
            continue
        
        left, right = id[0: len(id) // 2], id[len(id) // 2:] 
        if left == right:
            puzzle1 += i

print(f'Puzzle 1: {puzzle1}')