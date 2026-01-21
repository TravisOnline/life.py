import random
import os
import time

# Our empty matrix
grid_holder = [[0 for i in range(25)] for i in range(25)]

# Fill the grid with a random amount of alive and dying cells
def init_life():
    i = 0
    for row in grid_holder:
        j = 0
        for cell_value in row:
            cell_life_decider = (random.randint(1,100))
            # 1/10 chance for cell to spawn as alive
            if cell_life_decider >= 90:
                    grid_holder[i][j] = 1
            # 1/10 chance for cell to spawn as dying
            if cell_life_decider <= 10:
                    grid_holder[i][j] = 2
            j += 1
        i += 1

# Print our game to console, translate intiger cell values to human-readable blocks
def print_grid():
    for row in grid_holder:
        for cell_value in row:
            # 0 == Dead | 1 == Alive | 2 == Dying/Dead
            if cell_value == 0:
                print("  ", end="")
            if cell_value == 1:
                print("██", end="")
            if cell_value == 2:
                print("▒▒", end="")
            else:
                pass
        print()

# Check surrounding matrix values at an individual cell level to determine next round's actions
def check_neighbours(current_row, current_col):
    num_alive = 0
    for neighbour_rows in [-1, 0, 1]:
        for neighbour_cols in [-1, 0, 1]:
            # Skip current cell's position
            if neighbour_rows == 0 and neighbour_cols ==0:
                continue

            n_row, n_col = current_row + neighbour_rows, current_col + neighbour_cols

            # Make sure we're not checking out of bounds or wrapping around
            if 0 <= n_row < len(grid_holder) and 0 <= n_col < len(grid_holder[0]):
                if grid_holder[n_row][n_col] == 1:
                    num_alive += 1

    # If less than 2 neighbours and not already dead, trigger kill cell
    if num_alive < 2 and grid_holder[current_row][current_col] != 0:
        kill_cell(current_row, current_col)

    # If this cell is dying and only 2 neighbours, kill the cell, otherwise do nothing
    if num_alive == 2 and grid_holder[current_row][current_col] == 2:
        kill_cell(current_row, current_col)

    # Be alive if exactly 3 neighbours
    if num_alive == 3:
        grid_holder[current_row][current_col] = 1

    # Overpopulation leads to death
    if num_alive > 3:
        kill_cell(current_row, current_col)

def kill_cell(row, col):
    if grid_holder[row][col] == 1:
        grid_holder[row][col] = 2
    else:
        grid_holder[row][col] = 0

def clear_console():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


def main():
    clear_console()
    init_life()
    print_grid()
    time.sleep(0.5)
    while True:
        i = 0
        for row in grid_holder:
            j = 0
            for cell_value in row:
                check_neighbours(i, j)
                j += 1
            i += 1
        clear_console()
        print_grid()
        time.sleep(0.5)

if __name__ == "__main__":
    main()
