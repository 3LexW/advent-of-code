import os

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    line = f.readline().strip()

# Puzzle 1
order = "roygbv"
pos = 0
cycle = 0

for char in line:
    # Locate the char's location in the order
    char_in_order = order.index(char)
    if char_in_order <= pos:
        cycle += 1
    pos = char_in_order

print(f'Puzzle 1: {cycle * len(order) + pos}')

# Puzzle 2 - Greedy, join all characters together as looping have the best distance gain
counts = {}
for char in line:
    counts[char] = counts[char] + 1 if char in counts else 1

pos = 0
distance = 0
first_move_pos = len(order)

while len(counts) > 0:
    char = order[pos]
    if char in counts:
        distance += first_move_pos                  # Add the distance to reach the char
        distance += len(order) * (counts[char] - 1) # Add the distance of running back to the char again

        # Reset first move, and remove the char, as they are used up
        first_move_pos = len(order) 
        counts.pop(char, None)                      
    else:
        # Look for character behind the current position, one by one to walk the most distance for first move
        pos -= 1
        first_move_pos -= 1
        # Move to the last char of the order
        pos %= len(order)

print(f'Puzzle 2: {distance}')
