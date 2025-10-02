from .player import Player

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
                print("Invalid input, enter numbers 0-2.")
