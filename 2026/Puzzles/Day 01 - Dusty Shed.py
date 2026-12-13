import time
from traceback import print_tb


def part1(puzzle_input):
    lines = puzzle_input.split("\n")

    occurrence_dict = {}
    for line in lines:
        if line in occurrence_dict:
            occurrence_dict[line] = occurrence_dict[line] + 1
        else:
            occurrence_dict[line] = 1

    highest_3_keys = []
    for _ in range(3):
        high_value = 0
        high_key = ''
        for key, value in occurrence_dict.items():
            if value > high_value:
                high_value = value
                high_key = key
        highest_3_keys.append(high_key)
        occurrence_dict.pop(high_key)

    multiplied_value = 1
    for key_string in highest_3_keys:
        multiplied_value = multiplied_value * int(key_string)

    return multiplied_value


def part2(puzzle_input):
    lines = puzzle_input.split("\n")

    occurrence_dict = {}
    for line in lines:
        if line in occurrence_dict:
            occurrence_dict[line] = occurrence_dict[line] + 1
        else:
            occurrence_dict[line] = 1

    lowest_3_keys = []
    for _ in range(3):
        low_value = 10
        low_key = ''
        for key, value in occurrence_dict.items():
            if value < low_value:
                low_value = value
                low_key = key
        lowest_3_keys.append(low_key)
        occurrence_dict.pop(low_key)

    multiplied_value = 1
    for key_string in lowest_3_keys:
        multiplied_value = multiplied_value * int(key_string)

    return multiplied_value


if __name__ == "__main__":
    day = 1
    with open(rf'../Input/day{day}.txt', 'r') as f:
        puzzle_read = f.read()

    timer_start = time.perf_counter()
    result = part1(puzzle_read)
    print(f"Day {day}, Part 1 result is: {result}, computed in: {time.perf_counter() - timer_start:.3} seconds")

    timer_start = time.perf_counter()
    result = part2(puzzle_read)
    print(f"Day {day}, Part 2 result is: {result}, computed in: {time.perf_counter() - timer_start:.3} seconds")
