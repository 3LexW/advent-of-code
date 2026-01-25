import os

def solve_puzzle_1(points: list[int, int]) -> int:
    ans = 0
    for i in range(0, len(points)):
        for j in range(i + 1, len(points)):
            point_a, point_b = points[i], points[j]
            area = abs(point_a[0] - point_b[0] + 1) * abs(point_a[1] - point_b[1] + 1)
            # print(point_a, point_b, area)
            ans = max(ans, area)

    return ans

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [line.strip() for line in f.readlines()]

lines = [[int(x) for x in line.split(',')] for line in lines]

print(f'Puzzle 1: {solve_puzzle_1(lines)}')