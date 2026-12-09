
import numpy as np


class Board:

    EMPTY = 0
    BLACK = 1
    WHITE = 2

    def __init__(self, size: int = 9):
        if size < 5:
            raise ValueError("Board size must be at least 5")

        self.size = size

        self.grid = np.zeros(
            (size, size),
            dtype=np.uint8
        )

    def is_inside(self, row: int, col: int) -> bool:
        """判断坐标是否在棋盘范围内。"""
        return (
            0 <= row < self.size
            and 0 <= col < self.size
        )

    def is_empty(self, row: int, col: int) -> bool:
        """判断指定位置是否为空。"""
        return (
            self.is_inside(row, col)
            and self.grid[row, col] == self.EMPTY
        )

    def get(self, row: int, col: int) -> int:
        """获取指定位置的棋子。"""
        if not self.is_inside(row, col):
            raise IndexError("Position out of bounds")

        return int(self.grid[row, col])

    def place(self, row: int, col: int, player: int):
        """在指定位置放置棋子。"""
        if player not in (self.BLACK, self.WHITE):
            raise ValueError("Invalid player")

        if not self.is_empty(row, col):
            raise ValueError("Invalid move")

        self.grid[row, col] = player

    def legal_moves(self) -> list[tuple[int, int]]:
        """获取所有空白位置。"""
        positions = np.argwhere(
            self.grid == self.EMPTY
        )

        return [
            (int(row), int(col))
            for row, col in positions
        ]

    def is_full(self) -> bool:
        """判断棋盘是否已满。"""
        return bool(np.all(self.grid != self.EMPTY))

    def clone(self) -> "Board":
        """创建独立的棋盘副本。"""
        new_board = Board(self.size)
        new_board.grid = self.grid.copy()

        return new_board

    def reset(self):
        """清空棋盘。"""
        self.grid.fill(self.EMPTY)

    def __str__(self) -> str:
        symbols = {
            self.EMPTY: ".",
            self.BLACK: "X",
            self.WHITE: "O"
        }

        return "\n".join(
            " ".join(symbols[int(cell)] for cell in row)
            for row in self.grid
        )
