from utils import load_data
from collections import Counter

# return the data as a string
data = load_data(2)[0]

pattern = "roygbv"

def part_one():
    # determine at which point in the pattern we currently are
    pattern_pointer = 0
    
    # read instruction by instruction
    for program_input in data:
        # currently at a pattern pointer
        # looking for a program input

        relative_position = pattern_pointer % len(pattern)

        # Check if current pos is letter we looking for. if so then need to move to the next one, not this one
        if pattern[relative_position] == program_input:
            pattern_pointer += len(pattern)
            continue

        # get pattern indices of the respective waypoints
        current_index = pattern.index(pattern[relative_position])
        program_waypoint_index = pattern.index(program_input)

        if program_waypoint_index > current_index:
            # occurs after, simply subtract
            current_move_distance = program_waypoint_index - current_index
        else:
            # occurs before, have to get the offset of how far until the program waypoint
            current_move_distance = len(pattern) - current_index + program_waypoint_index

        pattern_pointer += current_move_distance

    return pattern_pointer


def part_two():
    available_waypoints = Counter(data)

    def _waypoints_remaining():
        # helper function to check if we have any more waypoints left in our program bank
        for remaining_waypoints in available_waypoints.values():
            if remaining_waypoints > 0:
                return True

        return False

    def _calculate_pattern_distance(current):
        # calculate how far our current position is from each remaining waypoints
        waypoint_distances = {}

        remaining_waypoints = [waypoint for waypoint in pattern if available_waypoints[waypoint] > 0]

        for waypoint in remaining_waypoints:
            if current == waypoint:
                waypoint_distances[waypoint] = len(pattern)
                continue
            
            current_index = pattern.index(current)
            waypoint_index = pattern.index(waypoint)

            if waypoint_index > current_index:
                waypoint_distances[waypoint] = waypoint_index - current_index
            else:
                waypoint_distances[waypoint] = len(pattern) - current_index + waypoint_index

        return waypoint_distances

    pattern_pointer = 0
    
    while _waypoints_remaining():
        current_waypoint = pattern[pattern_pointer % len(pattern)]

        instruction_distances = _calculate_pattern_distance(current_waypoint)

        best_instruction = None

        for instruction, distance in instruction_distances.items():
            if best_instruction is None or distance > instruction_distances[best_instruction]:
                best_instruction = instruction
    

        available_waypoints[best_instruction] -= 1
        pattern_pointer += instruction_distances[best_instruction]

    return pattern_pointer

print('Part 1', part_one())
print('Part 2', part_two())
