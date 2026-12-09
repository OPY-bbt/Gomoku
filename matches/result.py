from dataclasses import dataclass

from game.board import Board


@dataclass(frozen=True)
class MatchResult:

    winner: int

    board_size: int

    move_count: int

    duration: float

    history: tuple[tuple[int, int, int], ...]

    black_player: str

    white_player: str

    @property
    def is_draw(self) -> bool:
        return self.winner == Board.EMPTY

    @property
    def winner_name(self) -> str:

        if self.winner == Board.BLACK:
            return "Black"

        if self.winner == Board.WHITE:
            return "White"

        return "Draw"
