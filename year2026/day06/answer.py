import os
import copy

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [l.strip() for l in f.readlines()]

graph: dict[str, list[str]] = {}
for line in lines:
    (from_node, to_nodes) = line.split('-')
    for to_node in to_nodes.split(','):
        if from_node in graph:
            graph[from_node].append(to_node)
        else:
            graph[from_node] = [to_node]

        if to_node in graph:
            graph[to_node].append(from_node)
        else:
            graph[to_node] = [from_node]

# Ans1: Find the corners, remove it, remove add the connected nodes until the graph has 1 left
ans1 = copy.deepcopy(graph)
stack = []

# Corner has exactly 2 connection
stack.append([k for k, v in ans1.items() if len(v) == 2])

while len(ans1) > 1:
    nodes = stack.pop()
    next_round = []
    for node in nodes:
        if node in ans1:
            for connection in ans1[node]:
                next_round.append(connection)
            ans1.pop(node)
    stack.append(next_round)

print("Puzzle 1:", list(ans1.keys())[0])


# Ans2: Find the shortest distance from 1, 2, 3 -> 2026.
# Then grab all the possible location from 1, 2, 3 -> 2026. Find the interception.

def bfs(from_node: str, to_node: str) -> int:
    stack = [(from_node, 0)]
    visited = []
    while len(stack) > 0:
        (node, distance) = stack.pop(0)
        if node in visited:
            continue # Not shortest distance
        if node == to_node:
            return distance
        visited.append(node)
        for connection in graph[node]:
            stack.append((connection, distance + 1))

def triangular_location(list: list[list[int], int]):
    if len(list) != 3:
        raise Exception("Function require list size to be 3")
    diamonds: list[set[int]] = []

    for (coordinate, distance) in list:
        points = set()
        x, y, d = coordinate[0], coordinate[1], distance
        for dx in range(-d, d + 1):
            dy = d - abs(dx)
            points.add((x + dx, y + dy))
            points.add((x + dx, y - dy))
        diamonds.append(points)

    return diamonds[0].intersection(diamonds[1], diamonds[2])

ans2 = triangular_location([
    ((47, 30), bfs('1', '2026')), 
    ((29, 59), bfs('2', '2026')), 
    ((56, 35), bfs('3', '2026'))
])

print("Puzzle 2:", ans2)
print("I brute forced to try all answers. Not optimized.")
