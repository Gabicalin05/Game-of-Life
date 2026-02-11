import random
import os
from time import sleep

SIZE = 15

def clean():
    if os.name == 'nt':
        _ = os.system('cls')

def draw(grid):
    for row in grid:
        row_strings = []
        for cell in row:
            if cell == 1:
                row_strings.append('■')
            else:
                row_strings.append('□')
        row_line = ' '.join(row_strings)
        print(row_line)

def neighbors(grid, row, col):
    # counting living neighbors
    n = len(grid)
    alive = 0

    for i in [-1, 0, 1]:
        for j in [-1, 0, 1]:
            if i == 0 and j == 0:
                continue
            neighbor_row = (row + i) % n
            neighbor_col = (col + j) % n
            if grid[neighbor_row][neighbor_col] == 1:
                alive += 1

    return alive

def next_state(grid, row, col):
    alive_neighbors = neighbors(grid, row, col)
    if grid[row][col] == 1:
        if alive_neighbors < 2 or alive_neighbors > 3: # under/overpopulation
            return 0
        else:
            return 1
    else:
        if alive_neighbors == 3: # reproduction
            return 1
        else:
            return 0

def main():
    # random grid
    grid = []
    for i in range(SIZE):
        row = []
        for j in range(SIZE):
            value = random.choice([0, 1])
            row.append(value)
        grid.append(row)

    generation = 1

    while True:
        clean()
        print(f"Generation {generation}")
        draw(grid)
        sleep(0.25)

        new_grid = []
        for i in range(SIZE):
            new_row = []
            for j in range(SIZE):
                alive_next = next_state(grid, i, j)
                new_row.append(alive_next)
            new_grid.append(new_row)

        grid = new_grid
        generation += 1


if __name__ == '__main__':
    main()