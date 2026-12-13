import numpy as np
import pytest

from game.board import Board
from teacher.recognizer import PatternRecognizer


def create_test_board():

    board = Board(size=9)

    black_positions = [
        (2, 1),
        (2, 2),
        (2, 4),
        (1, 3),
        (3, 3),
    ]

    white_positions = [
        (2, 0),
        (5, 5),
        (6, 6),
    ]

    for row, col in black_positions:
        board.place(row, col, Board.BLACK)

    for row, col in white_positions:
        board.place(row, col, Board.WHITE)

    return board

def rotate_board(board, row, col, k):

    rotated = Board(size=board.size)

    rotated.grid = np.rot90(
        board.grid,
        k=k,
    ).copy()

    for _ in range(k % 4):

        row, col = (
            board.size - 1 - col,
            row,
        )

    return rotated, row, col

@pytest.mark.parametrize("k", [0, 1, 2, 3])
def test_rotation_symmetry(k):

    board = create_test_board()

    recognizer = PatternRecognizer()

    original = recognizer.analyze(
        board, 2, 3, Board.BLACK
    )

    rotated, row, col = rotate_board(
        board, 2, 3, k
    )

    transformed = recognizer.analyze(
        rotated,
        row,
        col,
        Board.BLACK,
    )

    assert sorted(original.patterns) == sorted(
        transformed.patterns
    )

    assert original.strongest == transformed.strongest

    assert original.is_double_three == transformed.is_double_three

    assert original.is_double_four == transformed.is_double_four

    assert original.is_four_three == transformed.is_four_three

@pytest.mark.parametrize("k", [0, 1, 2, 3])
def test_reflection_symmetry(k):

    board = create_test_board()

    recognizer = PatternRecognizer()

    original = recognizer.analyze(
        board, 2, 3, Board.BLACK
    )

    mirrored = Board(size=board.size)

    mirrored.grid = np.fliplr(
        board.grid
    ).copy()

    row = 2
    col = board.size - 1 - 3

    transformed_board, row, col = rotate_board(
        mirrored,
        row,
        col,
        k,
    )

    transformed = recognizer.analyze(
        transformed_board,
        row,
        col,
        Board.BLACK,
    )

    assert sorted(original.patterns) == sorted(
        transformed.patterns
    )

def test_color_symmetry():

    board = create_test_board()

    swapped = Board(size=board.size)

    swapped.grid = board.grid.copy()

    swapped.grid[
        board.grid == Board.BLACK
    ] = Board.WHITE

    swapped.grid[
        board.grid == Board.WHITE
    ] = Board.BLACK

    recognizer = PatternRecognizer()

    original = recognizer.analyze(
        board, 2, 3, Board.BLACK
    )

    transformed = recognizer.analyze(
        swapped, 2, 3, Board.WHITE
    )

    assert original.patterns == transformed.patterns
