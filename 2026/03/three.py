import numpy as np


def read_file(filename):
    with open(filename) as file:
        content = file.read()

        return content.strip().split("\n")


# Ensure the starting position is 1 and this can't go out of bounds
def check_grid_aligned_square(check_area, starting_pos, side_length):
    return (
        check_area[starting_pos[0] + side_length][starting_pos[1]] == 1
        and check_area[starting_pos[0]][starting_pos[1] + side_length] == 1
        and check_area[starting_pos[0] + side_length][starting_pos[1] + side_length]
        == 1
    )


def check_diagonal_square(check_area, starting_x, starting_y, delta_x, delta_y):
    # Check within range:
    third_x = starting_x - delta_y
    third_y = starting_y + delta_x

    if (
        third_x < len(check_area[0])
        and third_x >= 0
        and third_y < len(check_area)
        and third_y >= 0
    ):
        fourth_x = third_x + delta_x
        fourth_y = third_y + delta_y
        return (
            check_area[third_y][third_x] == 1
            and fourth_x < len(check_area[0])
            and fourth_x >= 0
            and fourth_y < len(check_area)
            and fourth_y >= 0
            and check_area[fourth_y][fourth_x] == 1
        )
    else:
        return False


lines = read_file("input/input.txt")

length = len(lines)
width = len(lines[0].strip())

detect_arr = np.zeros((length, width))

for n in range(length):
    for m in range(width):
        if lines[n][m] == "#":
            detect_arr[n][m] = 1

squares = 0

for n in range(length - 1):
    for m in range(width - 1):
        if detect_arr[n][m] == 1:
            for i in range(1, min((width - m) - 1, ((length - n) - 1)) + 1):
                if check_grid_aligned_square(
                    check_area=detect_arr, starting_pos=(n, m), side_length=i
                ):
                    squares += 1

print("Task one: " + str(squares))

# Part Two:
#   - For a u, find a v that doesn't share an x or y
#   - Compare the delta_x, delta_y
#   - Check the third point by u_x - delta_y, u_y - delta_x
#   - Check the fourth point by checking if the third point has a parallel line
for n in range(length - 1):
    for m in range(width - 1):
        for i in range(n, length):
            for j in range(m + 1, width):
                if (
                    detect_arr[n][m] == 1
                    and n != i
                    and j > m
                    and detect_arr[i][j] == 1
                    and check_diagonal_square(
                        check_area=detect_arr,
                        starting_x=m,
                        starting_y=n,
                        delta_x=j - m,
                        delta_y=i - n,
                    )
                ):
                    squares += 1

print("Task two: " + str(squares))
