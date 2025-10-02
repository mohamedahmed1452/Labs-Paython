class Board:
    # “setup” function for every new object
    def __init__(self):
        self.__grid = [] 
        # [
        # [' ', ' ', ' '], 
        # [' ', ' ', ' '], 
        # [' ', ' ', ' ']
        #]
        for i in range(3):
            row = []
            for j in range(3):
                row.append(" ")
            self.__grid.append(row)

    def display(self):
        for row in self.__grid:
            print("|".join(row)) # join the 3 cells with a "|" symbol
            print("-" * 5)       # print a line separator (-----)

    def update(self, row, col, symbol):
        if self.__grid[row][col] == " ":
            self.__grid[row][col] = symbol
            return True
        return False

    def check_winner(self, symbol):
        for i in range(3):
            if all(self.__grid[i][j] == symbol for j in range(3)) or \
               all(self.__grid[j][i] == symbol for j in range(3)):
                return True
        # Check diagonals
        if all(self.__grid[i][i] == symbol for i in range(3)) or \
           all(self.__grid[i][2-i] == symbol for i in range(3)):
            return True
        return False

    def is_full(self):
        return all(cell != " " for row in self.__grid for cell in row)
