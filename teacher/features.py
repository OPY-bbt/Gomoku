import numpy as np

from game.board import Board
from game.rules import Rules


class FeatureExtractor:

    BOUNDARY = 3

    DIRECTIONS = Rules.DIRECTIONS

    def __init__(self, radius: int = 4):

        if radius < 0:
            raise ValueError("Invalid radius")

        self.radius = radius

    @property
    def window_size(self) -> int:

        return self.radius * 2 + 1

    def extract_line(
        self,
        board: Board,
        row: int,
        col: int,
        dr: int,
        dc: int,
        virtual_player: int | None = None
    ) -> np.ndarray:
        """提取经过指定位置的一维棋盘序列。"""

        if not board.is_inside(row, col):
            raise ValueError("Invalid center position")

        if (dr, dc) not in self.DIRECTIONS:
            raise ValueError("Invalid direction")

        if virtual_player is not None:

            if virtual_player not in (
                Board.BLACK,
                Board.WHITE
            ):
                raise ValueError("Invalid player")

            if not board.is_empty(row, col):
                raise ValueError("Position is occupied")

        line = np.full(
            self.window_size,
            self.BOUNDARY,
            dtype=np.uint8
        )

        for index, offset in enumerate(
            range(-self.radius, self.radius + 1)
        ):

            r = row + offset * dr
            c = col + offset * dc

            if not board.is_inside(r, c):
                continue

            if offset == 0 and virtual_player is not None:

                line[index] = virtual_player

            else:

                line[index] = board.get(r, c)

        return line

    def extract(
        self,
        board: Board,
        row: int,
        col: int,
        virtual_player: int | None = None
    ) -> np.ndarray:
        """提取经过指定位置的四方向局部特征。"""

        lines = [
            self.extract_line(
                board,
                row,
                col,
                dr,
                dc,
                virtual_player
            )
            for dr, dc in self.DIRECTIONS
        ]

        return np.stack(lines, axis=0)
