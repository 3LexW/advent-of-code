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

ans2 = set()
visited = set()
stack = set()
stack.add(0)

def puz2_press_no(current: int, digit: int) -> int:
    val = int(f'{current}{digit}')
    return val if val <= 9999 else current

def puz2_press_times(current: int, digit: int) -> int:
    val = current * digit
    return val if val <= 9999 else current

def puz2_press_divide(current: int, digit: int) -> int:
    val = current // digit
    return val if val <= 9999 else current

def puz2_press_replace(current: int, replace_from: int, replace_to: int) -> int:
    val = int(str(current).replace(str(replace_from), str(replace_to)))
    return val if val <= 9999 else current

def puz2_press_oct(current: int) -> int:
    val = int(oct(current).split('o')[-1])
    return val if val <= 9999 else current

def puz2_press_bksp(current: int) -> int:
    val = current // 10
    return val if val <= 9999 else current

while len(stack) > 0:
    number = stack.pop()
    ans2.add(number)

    if number not in visited:
        visited.add(number)
        for button in buttons:
            if button == 'bksp':
                stack.add(puz2_press_bksp(number))
            elif button == 'oct':
                stack.add(puz2_press_oct(number))
            elif '->' in button:
                replace_from, replace_to = button.split('->')
                stack.add(puz2_press_replace(number, int(replace_from), int(replace_to)))
            elif '/' in button:
                stack.add(puz2_press_divide(number, int(button.replace('/', ''))))
            elif '*' in button:
                stack.add(puz2_press_times(number, int(button.replace('*', ''))))
            else:
                stack.add(puz2_press_no(number, int(button)))

print(f"Puzzle 2: {sum(ans2)}")
