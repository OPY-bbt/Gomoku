from time import perf_counter

from game.board import Board
from game.engine import GameEngine

from players.base import Player

from matches.result import MatchResult


class MatchRunner:

    def __init__(self, board_size: int = 9):

        self.board_size = board_size

    def run(
        self,
        black: Player,
        white: Player
    ) -> MatchResult:

        engine = GameEngine(
            size=self.board_size
        )

        players = {
            Board.BLACK: black,
            Board.WHITE: white,
        }

        start_time = perf_counter()

        while not engine.done:

            player = players[
                engine.current_player
            ]

            row, col = player.select_move(
                engine
            )

            engine.step(row, col)

        duration = perf_counter() - start_time

        assert engine.winner is not None

        return MatchResult(
            winner=engine.winner,
            board_size=self.board_size,
            move_count=engine.move_count,
            duration=duration,
            history=tuple(engine.history),
            black_player=type(black).__name__,
            white_player=type(white).__name__,
        )
