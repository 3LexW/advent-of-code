import os
import itertools

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [int(l.strip()) for l in f.readlines()]


# Puzzle 1
counts = {}
for line in lines:
    counts[line] = counts[line] + 1 if line in counts else 1

count_sorted = sorted(counts.items(), key=lambda item: item[1])

ans1 = 1
ans2 = 1
for count in count_sorted[-3:]:
    ans1 *= count[0]

for count in count_sorted[:3]:
    ans2 *= count[0]

print(f"Quiz 1: {ans1}")
print(f"Quiz 2: {ans2}")