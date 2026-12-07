
with open("./data/part-c.txt") as file:
    grid = [ [ 0 if c == "." else 1 for c in line ] for line in file.read().splitlines() ]

def get_four_neighbors(_grid: list[list[int]], x: int, y: int):
    return [
        _grid[x][y + 1], # up
        _grid[x + 1][y], # right
        _grid[x][y - 1], # down
        _grid[x - 1][y], # left
    ]

def get_eight_neighbors(_grid: list[list[int]], x: int, y: int):
    orthogonal = get_four_neighbors(_grid, x, y)
    diagonal = [
        _grid[x - 1][y - 1], # down left
        _grid[x - 1][y + 1], # down right
        _grid[x + 1][y - 1], # up left
        _grid[x + 1][y + 1], # up right
    ]
    return orthogonal + diagonal

def all_neighbors_at_least_this_deep(neighbours: list[int], depth: int):
    for n in neighbours:
        if n < depth:
            return False
    return True

def grid_sum(_grid: list[list[int]]):
    total = 0
    for row in _grid:
        total += sum(row)
    return total

def print_grid(_grid: list[list[int]]):
    for row in _grid:
        for cell in row:
            print(cell if cell >= 1 else " ", end="")
        print()

def dig(_grid: list[list[int]]) -> int:
    # track how many values we changed this run
    changed = 1

    # track current depth
    depth = 1

    # whilst we still find things to change
    while changed != 0:
        changed = 0

        for x in range(1, len(_grid) -1):
            for y in range(1, len(_grid[x]) -1):
                neighbors = get_eight_neighbors(_grid, x, y)
                # if the cell and all eight neighbours are at least as deep as the current depth
                if _grid[x][y] == depth and all_neighbors_at_least_this_deep(neighbors, depth):
                    _grid[x][y] = depth + 1
                    changed += 1

        depth += 1

    return grid_sum(_grid)

print(dig(grid))

# print_grid(grid)