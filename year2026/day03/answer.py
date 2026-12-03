import os
from pprint import pp

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [l.strip() for l in f.readlines()]

ans1 = 0
side_len = 2

def ans1_scan(side_length: int, graph: list[str]):
    ans = 0

    tl_row = 0
    tl_col = 0
    row_shift = 0
    col_shift = 0

    while tl_row + row_shift + side_length <= len(graph):
        while tl_col + col_shift + side_length <= len(graph[0]):
            tl = graph[tl_row + row_shift][tl_col + col_shift]
            tr = graph[tl_row + row_shift][tl_col + col_shift + side_length - 1]
            bl = graph[tl_row + row_shift + side_length - 1][tl_col + col_shift]
            br = graph[tl_row + row_shift + side_length - 1][tl_col + col_shift + side_length - 1]

            if tl == '#' and tr == '#' and bl == '#' and br == '#' :
                ans += 1

            col_shift += 1

        row_shift += 1
        col_shift = 0

    return ans

while side_len <= len(lines[0]) and side_len <= len(lines):
    # print(f"Running {side_len}x{side_len} test")
    ans1 += ans1_scan(side_len, lines)
    # Add side_len to check 3*3, 4*4, etc. until the right, or the bottom reach boundary
    side_len += 1

# print(f"Side length {side_len} reaches the boundary, scanning end")

print(f"Ans 1: {ans1}")
