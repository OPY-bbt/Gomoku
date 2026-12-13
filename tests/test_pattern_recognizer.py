import numpy as np
import pytest

from game.board import Board
from teacher.patterns import PatternType
from teacher.recognizer import PatternRecognizer


def test_empty_board():

    board = Board()
    recognizer = PatternRecognizer()

    result = recognizer.analyze(
        board, 4, 4, Board.BLACK
    )

    assert result.strongest == PatternType.NONE


def test_horizontal_open_four():

    board = Board()

    for col in (1, 2, 3):
        board.place(4, col, Board.BLACK)

    recognizer = PatternRecognizer()

    result = recognizer.analyze(
        board, 4, 4, Board.BLACK
    )

    assert result.horizontal == PatternType.OPEN_FOUR


def test_double_three():

    board = Board()

    board.place(4, 2, Board.BLACK)
    board.place(4, 3, Board.BLACK)

    board.place(2, 4, Board.BLACK)
    board.place(3, 4, Board.BLACK)

    recognizer = PatternRecognizer()

    result = recognizer.analyze(
        board, 4, 4, Board.BLACK
    )

    assert result.horizontal == PatternType.OPEN_THREE
    assert result.vertical == PatternType.OPEN_THREE

    assert result.open_three_count == 2
    assert result.is_double_three


def test_five():

    board = Board()

    for col in range(4):
        board.place(4, col, Board.BLACK)

    recognizer = PatternRecognizer()

    result = recognizer.analyze(
        board, 4, 4, Board.BLACK
    )

    assert result.has_five
    assert result.strongest == PatternType.FIVE


def test_no_board_mutation():

    board = Board()

    board.place(4, 3, Board.BLACK)

    before = board.grid.copy()

    recognizer = PatternRecognizer()

    recognizer.analyze(
        board, 4, 4, Board.BLACK
    )

    assert np.array_equal(
        board.grid,
        before,
    )


def test_occupied_position():

    board = Board()

    board.place(4, 4, Board.BLACK)

    recognizer = PatternRecognizer()

    with pytest.raises(ValueError):

        recognizer.analyze(
            board, 4, 4, Board.WHITE
        )


def test_invalid_position():

    board = Board()
    recognizer = PatternRecognizer()

    with pytest.raises(ValueError):

        recognizer.analyze(
            board, -1, 4, Board.BLACK
        )


def test_invalid_player():

    board = Board()
    recognizer = PatternRecognizer()

    with pytest.raises(ValueError):

        recognizer.analyze(
            board, 4, 4, 5
        )
