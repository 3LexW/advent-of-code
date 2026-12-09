import os
from pprint import pp
import copy

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    graph = [list(l.strip()) for l in f.readlines()]

original_graph = copy.deepcopy(graph)

def decude(graph: list[list[str]]):
    total_row = len(graph)
    total_col = len(graph[0])

    def write_cell(row, col):
        blocked_left = col == 0 or graph[row][col - 1] in ['|', '7', 'J', '#']
        blocked_right = col == total_col - 1 or graph[row][col + 1] in ['|', 'F', 'L', '#']
        blocked_top = row == 0 or graph[row - 1][col] in ['-', 'L', 'J', '#']
        blocked_bottom = row == total_row - 1 or graph[row + 1][col] in ['-', 'F', '7', '#']

        blk_cnt = sum([blocked_left, blocked_right, blocked_top, blocked_bottom])
        if blk_cnt == 2:
            if blocked_left and blocked_right:
                graph[row][col] = '|'
            elif blocked_left and blocked_top:
                graph[row][col] = 'F'
            elif blocked_left and blocked_bottom:
                graph[row][col] = 'L'
            elif blocked_right and blocked_top:
                graph[row][col] = '7'
            elif blocked_right and blocked_bottom:
                graph[row][col] = 'J'
            elif blocked_top and blocked_bottom:
                graph[row][col] = '-'
            return

        join_left = col > 0 and graph[row][col - 1] in ['-', 'L', 'F']
        join_right = col < total_col - 1 and graph[row][col + 1] in ['-', '7', 'J']
        join_top = row > 0 and graph[row - 1][col] in ['|', 'F', '7']
        join_bottom = row < total_col - 1 and graph[row + 1][col] in ['|', 'J', 'L']

        if join_left and join_right:
            graph[row][col] = '-'
        elif join_left and join_top:
            graph[row][col] = 'J'
        elif join_left and join_bottom:
            graph[row][col] = '7'
        elif join_right and join_top:
            graph[row][col] = 'L'
        elif join_right and join_bottom:
            graph[row][col] = 'F'
        elif join_top and join_bottom:
            graph[row][col] = '|'

    for row in range(0, total_row):
        for col in range(0, total_col):
            if original_graph[row][col] != '.':
                continue
            write_cell(row, col)

    return graph

def cnt_dot(graph: list[list[str]]):
    return sum([len([col for col in row if col == '.']) for row in graph])

def print_time(graph: list[list[str]]):
    total_row = len(graph)
    total_col = len(graph[0])

    def trace_print_time(trace: str):
        match trace:
            case '|':
                return 2
            case '-':
                return 3
            case 'F':
                return 5
            case '7':
                return 7
            case 'L':
                return 11
            case 'J':
                return 13
            case '.':
                return 0
            case '#': 
                return 0

    ans = 0
    for row in range(0, total_row):
        for col in range(0, total_col):
            ans += (1 + row + 1000 * col) * trace_print_time(graph[row][col])

    return ans

graph = decude(graph)
while cnt_dot(original_graph) != cnt_dot(graph):
    original_graph = copy.deepcopy(graph)
    graph = decude(graph)

print(print_time(graph))