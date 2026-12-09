from utils import load_data
from math import floor

data = load_data(5)[0]

def _apply_instruction(current_value, instruction):
    instruction = instruction.replace("[", "").replace("]", "")
    if '*' in instruction:
        current_value *= int(instruction[1:])
    elif '/' in instruction:
        current_value = int(floor(current_value / int(instruction[1:])))
    elif '->' in instruction:
        search = instruction[0]
        replace = instruction[3]

        current_str = str(current_value)
        current_arr = list(current_str)

        for index, ch in enumerate(current_str):
            if ch == search:
                current_arr[index] = replace

        
        current_value = int(''.join(current_arr))

    elif instruction == 'oct':
        rep = oct(current_value)[2:]
        current_value = int(rep)
    elif instruction == 'bksp':
        current_value = int((current_value - (current_value % 10)) / 10)
    else:
        if current_value == 0:
            current_value = int(instruction)
        else:
            current_value = current_value * 10 + int(instruction)

    return current_value

def part_one():
    current_value = 0

    instructions = data.split()

    visited = {0}
    level = {0}

    for _ in range(3):
        next_level = set()

        for n in level:
            for instruction in instructions:
                new_n = _apply_instruction(n, instruction)

                if new_n not in visited:
                    next_level.add(new_n)
                    visited.add(new_n)

        level = next_level

    
    return sum(visited)

print('Part 1', part_one())