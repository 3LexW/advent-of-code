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