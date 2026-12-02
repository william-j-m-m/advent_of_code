def get_ids_from_file(filename):
    with open(filename, "r") as file:
        content = file.read().strip()

        return content.split("\n")


def count_ids(list_ids):
    id_count = {}

    for id in list_ids:
        id_count[id] = id_count.get(id, 0) + 1

    return id_count


if __name__ == "__main__":
    content = get_ids_from_file("./inputs/input.txt")

    count = count_ids(list_ids=content)

    sorted_count = sorted(count, key=count.get, reverse=True)

    # Part One - multiply the top 3 ids
    print(
        "Output (task one): "
        + str(int(sorted_count[0]) * int(sorted_count[1]) * int(sorted_count[2]))
    )

    # Part Two - multiply the bottom 3 ids
    print(
        "Output (task two): "
        + str(int(sorted_count[-1]) * int(sorted_count[-2]) * int(sorted_count[-3]))
    )
