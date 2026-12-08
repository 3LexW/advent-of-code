import os
import re

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    seed = re.search('Seed: (.*)', f.readline()).group(1)
    password_start = int(re.search('Password start: (.*)', f.readline()).group(1))
    password_length = int(re.search('Password length: (.*)', f.readline()).group(1))

step = 1
window = 1
pw = seed

while len(pw) < password_start + password_length:
    substr = pw[step - 1: step + window - 1]
    pw = f'{pw}{substr[::-1]}'
    step += 1
    window += 1

print("Puzzle 1:", pw[password_start - 1: password_start - 1 + password_length])