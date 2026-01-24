import os
from pprint import pp

def solve_puzzle_1(graph: list[str]) -> int:
    ans = 0
    visited_points = set()
    check_points = []

    # Add S as the first check point
    check_points.append((0, graph[0].index('S')))

    while len(check_points) > 0:
        check_row, check_col = check_points.pop()

        # Ignore case
        if (check_row, check_col) in visited_points:
            continue
        
        visited_points.add((check_row, check_col))

        # Check point is at the end of graph
        if check_row == len(graph) - 1:
            continue

        # Check next row
        if graph[check_row + 1][check_col] == '^':
            ans += 1
            check_points.append((check_row + 1, check_col + 1))
            check_points.append((check_row + 1, check_col - 1))
        else:
            check_points.append((check_row + 1, check_col))

    return ans


def solve_puzzle_2(graph: list[str]) -> int:
    visited_points = {}
    check_points = {}
    
    def add_check_point(row, col, visited_times):
        if (row, col) not in check_points:
            check_points[(row, col)] = 0
        check_points[(row, col)] += visited_times

    # Add S as the first check point
    add_check_point(0, graph[0].index('S'), 1)

    while len(check_points) > 0:
        check_row, check_col = sorted(check_points.keys(), key=lambda x: (x[0], x[1]))[0]
        visited_times = check_points.pop((check_row, check_col))

        # Ignore case
        if (check_row, check_col) in visited_points:
            continue
        
        visited_points[(check_row, check_col)] = visited_times

        # Check point is at the end of graph
        if check_row == len(graph) - 1:
            continue

        # Check next row
        if graph[check_row + 1][check_col] == '^':
            add_check_point(check_row + 1, check_col + 1, visited_times)
            add_check_point(check_row + 1, check_col - 1, visited_times)
        else:
            add_check_point(check_row + 1, check_col, visited_times)

    last_points = {k: v for k, v in visited_points.items() if k[0] == len(graph) - 1}
    return sum(last_points.values())

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

print(f'Puzzle 1: {solve_puzzle_1(lines)}')
print(f'Puzzle 2: {solve_puzzle_2(lines)}')