from utils import load_data

data = load_data(3)

def part_one():
    squares = 0

    def _is_square(starting_position: tuple[int, int], size: int) -> bool:
        if size == 0:
            return False
            
        positions = [
            starting_position,                                              # Top Left
            (starting_position[0], starting_position[1] + size),            # Top Right
            (starting_position[0] + size, starting_position[1]),            # Bottom Left
            (starting_position[0] + size, starting_position[1] + size),     # Bottom Right
        ]

        for position in positions:
            # Row or Column exceed the bounds
            # (Never subtracting, always adding so only check one side)
            if position[0] >= len(data) or position[1] >= len(data[0]):
                return False

            if data[position[0]][position[1]] != "#":
                return False

        return True

    def _count_with_tree(tree: tuple[int, int]) -> int:
        squares = 0

        for size in range(0, len(data)):
            if _is_square(tree, size):
                squares += 1
        
        return squares

    squares = 0

    for row in range(len(data)):
        for column in range(len(data[0])):
            if data[row][column] != "#":
                continue
            
            squares += _count_with_tree((row, column))

    return squares


def part_two():
    squares = 0

    trees = set()

    for row in range(len(data)):
        for column in range(len(data[0])):
            if data[row][column] != "#":
                continue
            
            trees.add((row, column))


    for r1, c1 in trees:
        for r2, c2 in trees:
            if (r1, c1) == (r2, c2):
                continue

            dr = r2 - r1
            dc = c2 - c1

            third = (r1 + dc, c1 - dr)
            fourth = (r2 + dc, c2 - dr)

            if third in trees and fourth in trees:
                squares += 1

    return squares // 4

print('Part 1:', part_one())
print('Part 2:', part_two())