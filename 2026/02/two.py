colour_positions = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def get_directions_from_file(filename):
    with open(filename) as file:
        content = file.read().strip()

        return list(content)


def calculate_distance(starting_colour, target_colour):
    if colour_positions[target_colour] - colour_positions[starting_colour] >= 1:
        return colour_positions[target_colour] - colour_positions[starting_colour]
    else:
        return (colour_positions[target_colour] + 6) - colour_positions[starting_colour]


def calculate_walk(current_colour, list_dir):
    distance = 0

    for target in list_dir:
        distance += calculate_distance(
            starting_colour=current_colour, target_colour=target
        )
        current_colour = target

    return distance


if __name__ == "__main__":
    directions = get_directions_from_file(filename="input/input.txt")

    # Part 1: Sum the distance travelled for every movement
    part_1_dist = calculate_walk(current_colour="r", list_dir=directions)

    print(f"Total Distance: {part_1_dist}")

    # Part Two: Count the instance of each letter
    count_movements = {}
    for movement in directions:
        count_movements[movement] = count_movements.get(movement, 0) + 1

    # Greatest distance is red, then working backwards through the colours
    biggest_walk = ""
    for colour in ("r", "v", "b", "g", "y", "o"):
        biggest_walk += colour * count_movements.get(colour, 0)

    print(
        f"Longest distance: {calculate_walk(current_colour='r', list_dir=biggest_walk)}"
    )
