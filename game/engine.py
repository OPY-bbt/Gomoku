
from game.board import Board
from game.rules import Rules


class GameEngine:

    def __init__(self, size: int = 9):
        self.board = Board(size)
        self.current_player = Board.BLACK
        self.winner: int | None = None
        self.done = False

        self.history: list[tuple[int, int, int]] = []

    def reset(self):
        """重置游戏状态。"""

        self.board.reset()
        self.current_player = Board.BLACK
        self.winner = None
        self.done = False
        self.history.clear()

    def legal_moves(self) -> list[tuple[int, int]]:
        """获取当前游戏的合法落子位置。"""

        if self.done:
            return []

        return self.board.legal_moves()

    def step(self, row: int, col: int):
        """执行一次落子并更新游戏状态。"""

        # 1. 检查游戏是否结束
        if self.done:
            raise RuntimeError("Game is already over")

        # 2. 检查落子是否合法
        if not Rules.is_legal_move(self.board, row, col):
            raise ValueError("Invalid move")

        player = self.current_player

        # 3. 执行落子
        self.board.place(row, col, player)

        # 4. 记录历史
        self.history.append((row, col, player))

        # 5. 判断胜利
        if Rules.check_win(self.board, row, col):
            self.winner = player
            self.done = True
            return

        # 6. 判断平局
        if self.board.is_full():
            self.winner = Board.EMPTY
            self.done = True
            return

        # 7. 切换执棋方
        self.current_player = 3 - player

    def clone(self) -> "GameEngine":
        """复制完整游戏状态。"""

        engine = GameEngine(self.board.size)

        engine.board = self.board.clone()
        engine.current_player = self.current_player
        engine.winner = self.winner
        engine.done = self.done
        engine.history = self.history.copy()

        return engine

    @property
    def move_count(self) -> int:
        """当前已经执行的落子次数。"""

        return len(self.history)
