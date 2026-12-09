
from game.board import Board


class Rules:

    WIN_LENGTH = 5

    DIRECTIONS = (
        (0, 1),
        (1, 0),
        (1, 1),
        (1, -1),
    )

    @staticmethod
    def is_legal_move(
        board: Board,
        row: int,
        col: int
    ) -> bool:
        return board.is_empty(row, col)

    @staticmethod
    def count_direction(
        board: Board,
        row: int,
        col: int,
        dr: int,
        dc: int,
        player: int
    ) -> int:
        """统计单个方向连续同色棋子的数量，不包含起点。"""

        if (dr, dc) == (0, 0):
            raise ValueError("Invalid direction")

        if player not in (Board.BLACK, Board.WHITE):
            raise ValueError("Invalid player")

        count = 0

        r = row + dr
        c = col + dc

        while board.is_inside(r, c):
            if board.get(r, c) != player:
                break

            count += 1

            r += dr
            c += dc

        return count

    @staticmethod
    def check_win(
        board: Board,
        row: int,
        col: int
    ) -> bool:
        """判断指定位置的棋子是否形成五连。"""

        if not board.is_inside(row, col):
            return False

        player = board.get(row, col)

        if player == Board.EMPTY:
            return False

        for dr, dc in Rules.DIRECTIONS:

            forward = Rules.count_direction(
                board, row, col,
                dr, dc, player
            )

            backward = Rules.count_direction(
                board, row, col,
                -dr, -dc, player
            )

            total = 1 + forward + backward

            if total >= Rules.WIN_LENGTH:
                return True

        return False

    @staticmethod
    def check_draw(
        board: Board,
        row: int,
        col: int
    ) -> bool:
        """棋盘已满且最后一次落子未获胜。"""
        return (
            board.is_full()
            and not Rules.check_win(board, row, col)
        )

    @staticmethod
    def is_terminal(
        board: Board,
        row: int,
        col: int
    ) -> bool:
        """判断最后一次落子后游戏是否结束。"""
        return (
            Rules.check_win(board, row, col)
            or board.is_full()
        )
