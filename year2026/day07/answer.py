import os

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [l.strip() for l in f.readlines()]

# First get the "is at" points
# Then get from "from X" points
# Finally get the between points

graph = {}
at_lines = [l for l in lines if 'is at' in l]
not_at_lines = [l for l in lines if 'is at' not in l]


for l in at_lines:
    key = l.split('is at')[0].strip()
    coor = tuple([int(n) for n in (l.split('is at')[1].strip().split(',')[0:2])])
    graph[key] = coor

while len(not_at_lines) > 0:
    l = not_at_lines.pop(0)

    key = l.split('is')[0].strip()
    if 'from' in l:
        from_node = l.split('from')[1].strip()
        if from_node not in graph.keys():
            not_at_lines.append(l)
            continue

        (dx, dy) = tuple([int(v.strip()) for v in l.split('is')[1].strip().split('from')[0].strip().split(',')])
        graph[key] = (graph[from_node][0] + dx, graph[from_node][1] + dy)

    if 'between' in l:
        (node_a, node_b) = [v.strip() for v in l.split('between')[1].strip().split('and')]
        if node_a not in graph.keys() or node_b not in graph.keys():
            not_at_lines.append(l)
            continue

        x = (graph[node_a][0] + graph[node_b][0]) / 2
        y = (graph[node_a][1] + graph[node_b][1]) / 2

        graph[key] = (x, y)

    if key == 'SHOVEL':
        break

print(graph['SHOVEL'])