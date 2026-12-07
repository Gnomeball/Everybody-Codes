def round_result(grid):
    result = ""
    for row in grid:
        result += str(row[0])
    return result

def run_round(grid):
    if not grid or not grid[0]:
        raise ValueError("The source column must contain a Clapper.")

    source_column = grid[0]
    if len(grid) > 1:
        destination = grid[1]
    else:
        destination = source_column[1:]
    if not destination:
        raise ValueError("The destination column must contain a member to high-five.")

    # capture the clapper
    clapper = grid[0][0]
    # shift the columns so we're always clapping the first column
    grid[0].pop(0)
    grid.append(grid[0])
    grid.pop(0)

    column_length = len(grid[0])
    clap_position = (clapper - 1) % (2 * column_length)
    if clap_position < column_length:
        insertion_index = clap_position
    else:
        insertion_index = 2 * column_length - clap_position
    grid[0].insert(insertion_index, clapper)

def run_rounds(grid, rounds):
    original_order = list(grid)
    for _ in range(rounds):
        run_round(grid)
        # print(round_result(original_order))
    grid[:] = original_order
    return round_result(original_order)

def run_until_result_repeats(grid, target_count=2024):
    if target_count < 1:
        raise ValueError("The result repeat count must be positive.")

    original_order = list(grid)
    rounds = {}
    round_number = 0
    while True:
        run_round(grid)
        round_number += 1
        result = round_result(original_order)
        rounds[result] = rounds.get(result, 0) + 1
        if rounds[result] == target_count:
            grid[:] = original_order
            return int(result) * round_number

def run_until_cycle(grid):
    original_order = list(grid)
    column_count = len(original_order)
    seen_states = set()
    highest_shout = 0
    source_phase = 0

    while True:
        arrangement = tuple(tuple(column) for column in original_order)
        state = (arrangement, source_phase)
        if state in seen_states:
            grid[:] = original_order
            return highest_shout
        seen_states.add(state)

        run_round(grid)
        highest_shout = max(highest_shout, int(round_result(original_order)))
        source_phase = (source_phase + 1) % column_count

def load_columns(path):
    with open(path) as file:
        rows = [list(map(int, line.split())) for line in file.read().splitlines()]
    return [[row[i] for row in rows] for i in range(len(rows[0]))]

def main():
    print(run_rounds(load_columns("./data/part-a.txt"), 10))
    print(run_until_result_repeats(load_columns("./data/part-b.txt")))
    print(run_until_cycle(load_columns("./data/part-c.txt")))


if __name__ == "__main__":
    main()
