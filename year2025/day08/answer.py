import os
import math

from pprint import pp

def get_distance(a: tuple[int], b: tuple[int]) -> float:
    return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)

def connect_boxes(circuits: list[set[tuple[int]]], a: tuple[int], b: tuple[int]) -> list[set[tuple[int]]]:
    from_index = next((i for i, x in enumerate(circuits) if b in x), -1)
    to_index = next((i for i, x in enumerate(circuits) if a in x), -1)

    if from_index != to_index:
        for x in circuits[from_index]:
            circuits[to_index].add(x)
        circuits.pop(from_index)

    return circuits

def solve_puzzle_1(distanecs: tuple[tuple[int], tuple[int], float], circuits = list[set[tuple[int]]]):
    for i in range(0, 1000):
        a, b, _ = distances[i]
        circuits = connect_boxes(circuits, a, b)

    largest_circuits = sorted([len(x) for x in circuits], reverse=True)[:3]
    return math.prod(largest_circuits)

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [tuple([int(n) for n in line.strip().split(',')]) for line in f.readlines()]
    lines = sorted(lines, key=lambda x: (x[0], x[1], x[2]))

distances = []

for i in range(0, len(lines)):
   for j in range(i + 1, len(lines)):
       distances.append((lines[i], lines[j], get_distance(lines[i], lines[j])))

distances = sorted(distances, key=lambda x: x[2])
circuits = [set([x]) for x in lines]

print(f'Puzzle 1: {solve_puzzle_1(distances, circuits)}')