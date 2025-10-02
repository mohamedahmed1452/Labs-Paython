# Task Description:
# design and implement a Tic-Tac-Toe game in Python using Object-Oriented Programming (OOP) concepts.
# The game should allow the player to choose whether to play with a friend (human vs human) 
# or against the computer (human vs computer).

# Requirements:

# 1. Core Classes:
#    - Player
#      - Attributes: name, symbol (X or O).
#      - Methods: make_move(board).
#    - HumanPlayer (inherits from Player)
#      - Implements make_move() by asking the user for input.
#    - ComputerPlayer (inherits from Player)
#      - Implements make_move() by choosing a move automatically (random or simple strategy).
#    - Board
#      - Attributes: 3x3 grid.
#      - Methods: display(), update(position, symbol), check_winner(), is_full().
#    - Game
#      - Attributes: players, board, current_turn.
#      - Methods: play(), switch_turns().

# 2. OOP Concepts to Use:
#    - Encapsulation: Keep the board grid private, only modify it using methods.
#    - Inheritance: HumanPlayer and ComputerPlayer inherit from Player.
#    - Polymorphism: make_move() behaves differently depending on the type of player.
#    - Special Methods: Implement __str__() for board display formatting.

# 3. Game Flow:
#    - The program starts by asking:
#      Do you want to play with a friend (1) or vs computer (2)?
#    - If option 1 → two human players enter their names.
#    - If option 2 → one human player enters their name, and the opponent is the computer.
#    - Players take turns placing X or O on the grid.
#    - After each move, the board is displayed.
#    - The game checks if a player has won or if the board is full (draw).
#    - Print the winner or “It’s a draw!” at the end.

# Deliverables:
# - A single Python script (tic_tac_toe.py).
# - The game must run from the terminal using:
#   python tic_tac_toe.py
# - Code should be clean, well-structured, and commented.
# - Every student must attach Code and screenshots of the game in BOTH modes (one with a friend and one against the computer) and place them inside a lab4 folder.


import random

# ---------- Board Class ----------
class Board:
    def __init__(self):
        self.__grid = [[" " for _ in range(3)] for _ in range(3)]

    def display(self):
        for row in self.__grid:
            print("|".join(row))
            print("-" * 5)

    def update(self, row, col, symbol):
        if self.__grid[row][col] == " ":
            self.__grid[row][col] = symbol
            return True
        return False

    def check_winner(self, symbol):
        for i in range(3):
            if all(self.__grid[i][j] == symbol for j in range(3)):  # row
                return True
            if all(self.__grid[j][i] == symbol for j in range(3)):  # column
                return True
        if all(self.__grid[i][i] == symbol for i in range(3)):      # diagonal
            return True
        if all(self.__grid[i][2 - i] == symbol for i in range(3)):  # anti-diagonal
            return True
        return False

    def is_full(self):
        return all(cell != " " for row in self.__grid for cell in row)


# ---------- Player Classes ----------
class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol

    def make_move(self, board):
        raise NotImplementedError


class HumanPlayer(Player):
    def make_move(self, board):
        while True:
            try:
                row = int(input(f"{self.name}, enter row (0-2): "))
                col = int(input(f"{self.name}, enter col (0-2): "))
                if board.update(row, col, self.symbol):
                    break
                else:
                    print("Cell taken! Try again.")
            except ValueError:
                print("Enter numbers only (0-2).")


class ComputerPlayer(Player):
    def make_move(self, board):
        print(f"{self.name} is thinking...")
        while True:
            row, col = random.randint(0, 2), random.randint(0, 2)
            if board.update(row, col, self.symbol):
                break


# ---------- Game Class ----------
class Game:
    def __init__(self, player1, player2):
        self.board = Board()
        self.players = [player1, player2]
        self.current_turn = 0

    def switch_turns(self):
        self.current_turn = 1 - self.current_turn

    def play(self):
        while True:
            self.board.display()
            player = self.players[self.current_turn]
            player.make_move(self.board)

            if self.board.check_winner(player.symbol):
                self.board.display()
                print(f"{player.name} wins! 🎉")
                break

            if self.board.is_full():
                self.board.display()
                print("It's a draw! 🤝")
                break

            self.switch_turns()


# ---------- Main ----------
if __name__ == "__main__":
    print("Welcome to Tic-Tac-Toe!")
    mode = input("Play with a friend (1) or vs computer (2)? ")

    if mode == "1":
        name1 = input("Enter Player 1 name: ")
        name2 = input("Enter Player 2 name: ")
        player1 = HumanPlayer(name1, "X")
        player2 = HumanPlayer(name2, "O")
    else:
        name1 = input("Enter your name: ")
        player1 = HumanPlayer(name1, "X")
        player2 = ComputerPlayer("Computer", "O")

    game = Game(player1, player2)
    game.play()
