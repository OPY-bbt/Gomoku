import numpy as np

from game.board import Board
from game.engine import GameEngine
from game.rules import Rules

from players.random_player import RandomPlayer

from teacher.recognizer import PatternRecognizer


def test_win_consistency():

    recognizer = PatternRecognizer()

    player = RandomPlayer(seed=42)

    for _ in range(20):

        engine = GameEngine(size=9)

        while not engine.done:

            row, col = player.select_move(engine)

            current_player = engine.current_player

            analysis = recognizer.analyze(
                engine.board,
                row,
                col,
                current_player,
            )

            # 创建独立棋盘
            simulated = engine.board.clone()

            # 执行真实落子
            simulated.place(
                row,
                col,
                current_player,
            )

            expected = Rules.check_win(
                simulated,
                row,
                col,
            )

            assert analysis.has_five == expected

            engine.step(row, col)

def test_all_candidates_without_mutation():

    board = Board(size=9)

    board.place(4, 4, Board.BLACK)
    board.place(3, 3, Board.WHITE)
    board.place(4, 5, Board.BLACK)

    original = board.grid.copy()

    recognizer = PatternRecognizer()

    for row, col in board.legal_moves():

        for player in (Board.BLACK, Board.WHITE):

            recognizer.analyze(
                board,
                row,
                col,
                player,
            )

            assert np.array_equal(
                board.grid,
                original,
            )

def test_deterministic_analysis():

    board = Board(size=9)

    board.place(4, 2, Board.BLACK)
    board.place(4, 3, Board.BLACK)

    recognizer = PatternRecognizer()

    expected = recognizer.analyze(
        board, 4, 4, Board.BLACK
    )

    for _ in range(100):

        actual = recognizer.analyze(
            board, 4, 4, Board.BLACK
        )

        assert actual == expected
