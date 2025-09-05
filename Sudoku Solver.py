import numpy as np

sudoku_grid = [
            [0,0,8,0,0,0,0,1,6],
            [5,0,0,0,9,2,0,0,8],
            [0,0,0,1,0,0,0,0,0],
            [9,0,0,3,0,0,8,2,0],
            [0,2,0,0,0,0,0,7,0],
            [0,8,4,0,0,6,0,0,5],
            [0,0,0,0,0,3,0,0,0],
            [4,0,0,9,6,0,0,0,2],
            [1,6,0,0,0,0,7,0,0]
          ]

def valid(row, column, number):
    for i in range(9):
        if sudoku_grid[row][i] == number or sudoku_grid[i][column] == number:
            return False
        
    square_row = (row//3) * 3
    square_column = (column//3) * 3

    for i in range(3):
        for j in range(3):
            if sudoku_grid[square_row+i][square_column+j] == number:
                return False
    return True
 
def solve():
    global sudoku_grid
    for i in range(9):
        for j in range(9):
            if sudoku_grid[i][j] == 0:
                for n in range(1,10):
                    if valid(i,j,n) == True:
                        sudoku_grid[i][j] = n
                        solve()
                        sudoku_grid[i][j] = 0
                return
    print(np.matrix(sudoku_grid))

solve()