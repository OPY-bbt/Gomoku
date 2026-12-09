
from game.board import Board
from game.engine import GameEngine
from players.base import Player


class HumanPlayer(Player):

    def select_move(
        self,
        engine: GameEngine
    ) -> tuple[int, int]:

        name = (
            "Black"
            if engine.current_player == Board.BLACK
            else "White"
        )

        while True:
            value = input(
                f"{name}, enter row and col: "
            )

            try:
                row, col = map(int, value.split())

                return row, col

            except ValueError:
                print("Invalid input. Example: 4 4")
