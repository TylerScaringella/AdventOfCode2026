from utils import load_data

data = load_data(4)

def _find_minimum_pattern(barcode: str) -> int:
    known = [(index, color) for index, color in enumerate(barcode) if barcode[index] != "?"]

    unique = set()
    for (index, color) in known:
        unique.add(color)

    if len(known) == 0:
        return 1

    lower_bound = len(unique)
    upper_bound = known[-1][0] - known[0][0] + 1

    for k_size in range(lower_bound, upper_bound+1):
        pattern = {}
        valid = True

        for (index, color) in known:
            slot = index % k_size

            if slot not in pattern:
                pattern[slot] = color
            elif pattern[slot] != color:
                valid = False
                break

        if valid:
            return k_size

    total = 0

    for barcode in data:
        total += _find_minimum_pattern(barcode)

    return total

def part_one():
    return _find_minimum_pattern(data)

def part_two():
    joined_data = ''.join(data)
    return _find_minimum_pattern(joined_data)

print('Part 1', part_one())
print('Part 2', part_two())