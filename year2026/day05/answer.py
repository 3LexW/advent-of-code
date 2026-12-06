import os, re

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    buttons = [b.replace('[', '').replace(']', '') for b in f.readline().split(' ')]

ans1 = set()
visited = set()
stack = {(0, 0)} # First is the digit pad, second is the current step

def press_no(current: int, digit: int) -> int:
    return int(f'{current}{digit}')

def press_times(current: int, digit: int) -> int:
    return current * digit

def press_divide(current: int, digit: int) -> int:
    return current // digit

def press_replace(current: int, replace_from: int, replace_to: int) -> int:
    return int(str(current).replace(str(replace_from), str(replace_to)))

def press_oct(current: int) -> int:
    return int(oct(current).split('o')[-1])

def press_bksp(current: int) -> int:
    return current // 10

print(buttons)

while len(stack) > 0:
    number, step = stack.pop()
    ans1.add(number)

    if (step < 3) and ((number, step) not in visited):
        visited.add((number, step))
        for button in buttons:
            if button == 'bksp':
                stack.add((press_bksp(number), step + 1))
            elif button == 'oct':
                stack.add((press_oct(number), step + 1))
            elif '->' in button:
                replace_from, replace_to = button.split('->')
                stack.add((press_replace(number, int(replace_from), int(replace_to)), step + 1))
            elif '/' in button:
                stack.add((press_divide(number, int(button.replace('/', ''))), step + 1))
            elif '*' in button:
                stack.add((press_times(number, int(button.replace('*', ''))), step + 1))
            else:
                stack.add((press_no(number, int(button)), step + 1))

print(f"Puzzle 1: {sum(ans1)}")