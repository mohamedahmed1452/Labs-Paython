from .player import Player
import random

class ComputerPlayer(Player):
    def make_move(self, board):
        print(f"{self.name} is thinking...")
        while True:
            row, col = random.randint(0, 2), random.randint(0, 2)
            if board.update(row, col, self.symbol):
                break