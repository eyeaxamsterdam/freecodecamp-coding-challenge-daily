"""
Game of Life
Given a matrix (array of arrays) representing the current state in Conway's Game of Life, return the next state of the matrix using these rules:

Each cell is either 1 (alive) or 0 (dead).
A cell's neighbors are the up to eight surrounding cells (vertically, horizontally, and diagonally).
Cells on the edges have fewer than eight neighbors.

Rules for updating each cell:

Any live cell with fewer than two live neighbors dies (underpopulation).
Any live cell with two or three live neighbors lives on.
Any live cell with more than three live neighbors dies (overpopulation).
Any dead cell with exactly three live neighbors becomes alive (reproduction).

For example, given:

`json
[
  [0, 1, 0],
  [0, 1, 1],
  [1, 1, 0]
]
`

return:

`json
[
  [0, 1, 1],
  [0, 0, 1],
  [1, 1, 1]
]
`

Each cell updates according to the number of live neighbors. For instance, [0][0] stays dead (2 live neighbors), [0][1] stays alive (2 live neighbors), [0][2] dies (3 live neighbors), and so on.

Link: https://www.freecodecamp.org/learn/daily-coding-challenge/12-13
"""

def game_of_life(grid):
    def get_neighbors(r,c):
        rows,cols = len(grid), len(grid[0])
        neighbors = 0
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                if dr == 0 and dc == 0:
                    continue
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0<= nc < cols:
                    neighbors += grid[nr][nc]
        return neighbors
    
    new_grid = []
    for i,row in enumerate(grid):
        new_row = []
        for j,num in enumerate(row):
            next_num = grid[i][j]
            checking = get_neighbors(i,j)
            if next_num == 0:
                if checking == 3:
                    next_num = 1
            else:
                if checking < 2 or checking > 3:
                    next_num = 0
            new_row.append(next_num)
        new_grid.append(new_row)
    print(new_grid)
    return new_grid


import os
import sys
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
from helpers.run_tests import run_tests

run_tests(game_of_life, [
    """from unittest import TestCase
TestCase().assertEqual(game_of_life([[0, 1, 0], [0, 1, 1], [1, 1, 0]]), [[0, 1, 1], [0, 0, 1], [1, 1, 1]])""",
    """from unittest import TestCase
TestCase().assertEqual(game_of_life([[1, 1, 0, 0], [1, 0, 1, 0], [0, 1, 1, 1], [0, 0, 1, 0]]), [[1, 1, 0, 0], [1, 0, 0, 1], [0, 0, 0, 1], [0, 1, 1, 1]])""",
    """from unittest import TestCase
TestCase().assertEqual(game_of_life([[1, 0, 0], [0, 1, 0], [0, 0, 1]]), [[0, 0, 0], [0, 1, 0], [0, 0, 0]])""",
    """from unittest import TestCase
TestCase().assertEqual(game_of_life([[0, 1, 1, 0], [1, 1, 0, 1], [0, 1, 1, 0], [0, 0, 1, 0]]), [[1, 1, 1, 0], [1, 0, 0, 1], [1, 0, 0, 1], [0, 1, 1, 0]])""",
])
