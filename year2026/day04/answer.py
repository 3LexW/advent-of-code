import os

with open(f"{os.path.dirname(__file__)}/input.txt") as f:
    lines = [l.strip() for l in f.readlines()]

ans1 = 0

def solve_line(line: str):
    check_len = 1
    check_str = line[0: check_len]
    pointer = 0

    while pointer < len(line):
        match_line = line[pointer: pointer + check_len]
        if match_line != check_str:
            if pointer + check_len > len(line) and check_str.startswith(match_line):
                # Exit condition: It reaches the end of the line and it matches:
                return check_len

            # Check question mark, update check_str
            for i in range(0, min(check_len, len(match_line))):
                if check_str[i] != match_line[i] and match_line[i] != '?':
                    if check_str[i] == '?':
                        check_str = check_str[:i] + match_line[i] + check_str[i+1:]
                    else:
                        # Fail, extend
                        pointer = - check_len - 1
                        check_len += 1
                        check_str = line[0: check_len]
                        break

        pointer += check_len

    # Final case: the entire line is the only pattern
    return check_len

for line in lines:
    ans1 += solve_line(line)

print(f'Puzzle 1: {ans1}')
print(f"Puzzle 2: {solve_line(''.join(lines))}")
