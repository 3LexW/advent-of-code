import os
from pprint import pp
from itertools import groupby

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [l.strip() for l in f.readlines()]
    graphs = [list(g) for k, g in groupby(lines, key=bool) if k]

def bfs(graph: list[str], starting_pos: tuple[int]):
    stack = [(starting_pos[0], starting_pos[1], 0)]
    visited = set()

    while len(stack) > 0:
        row, col, step = stack.pop()
        if row < 0 or col < 0 or row >= len(graph) or col >= len(graph[0]):
            continue
        if (row, col) in visited:
            continue
        if graph[row][col] in ['#']:
            continue

        visited.add((row, col))

        if graph[row][col] == 'S':
            return step

        for (rshift, cshift) in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
            stack.append((row + rshift, col + cshift, step + 1))

    return None

ans1 = 1

for graph in graphs:
    graph_ans = 0

    for row in range(0, len(graph)):
        for col in range(0, len(graph[row])):
            if graph[row][col] == '@':
                graph_ans += bfs(graph, (row, col))

    ans1 *= graph_ans

print("Puzzle 1: ", ans1)