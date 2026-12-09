
import pytest

from game.board import Board
from game.rules import Rules


@pytest.mark.parametrize(
    "dr, dc",
    [
        (0, 1),
        (1, 0),
        (1, 1),
        (1, -1),
    ]
)
@pytest.mark.parametrize(
    "player",
    [Board.BLACK, Board.WHITE]
)
def test_win_in_four_directions(dr, dc, player):
    board = Board()

    for i in range(-2, 3):
        board.place(
            4 + i * dr,
            4 + i * dc,
            player
        )

    assert Rules.check_win(board, 4, 4)


def test_four_stones_not_win():
    board = Board()

    for col in range(4):
        board.place(4, col, Board.BLACK)

    assert not Rules.check_win(board, 4, 3)


def test_six_stones_win():
    board = Board()

    for col in range(6):
        board.place(4, col, Board.BLACK)

    assert Rules.check_win(board, 4, 5)


def test_interrupted_line():
    board = Board()

    for col in [0, 1, 2, 4, 5]:
        board.place(4, col, Board.BLACK)

    board.place(4, 3, Board.WHITE)

    assert not Rules.check_win(board, 4, 2)


def test_win_at_board_edge():
    board = Board()

    for col in range(5):
        board.place(0, col, Board.BLACK)

    assert Rules.check_win(board, 0, 0)


def test_empty_position_not_win():
    board = Board()

    assert not Rules.check_win(board, 4, 4)


def test_out_of_bounds_not_win():
    board = Board()

    assert not Rules.check_win(board, -1, 4)
    assert not Rules.check_win(board, 9, 4)


def test_legal_move():
    board = Board()

    assert Rules.is_legal_move(board, 4, 4)

    board.place(4, 4, Board.BLACK)

    assert not Rules.is_legal_move(board, 4, 4)
    assert not Rules.is_legal_move(board, -1, 4)


def test_count_direction():
    board = Board()

    for col in range(2, 7):
        board.place(4, col, Board.BLACK)

    assert Rules.count_direction(
        board, 4, 4, 0, 1, Board.BLACK
    ) == 2

    assert Rules.count_direction(
        board, 4, 4, 0, -1, Board.BLACK
    ) == 2


def test_terminal_win():
    board = Board()

    for col in range(5):
        board.place(4, col, Board.BLACK)

    assert Rules.is_terminal(board, 4, 4)
    assert not Rules.check_draw(board, 4, 4)


def test_not_terminal():
    board = Board()
    board.place(4, 4, Board.BLACK)

    assert not Rules.is_terminal(board, 4, 4)
    assert not Rules.check_draw(board, 4, 4)


def test_draw():
    board = Board()

    for row in range(board.size):
        for col in range(board.size):
            player = 1 + ((row + col // 2) % 2)
            board.place(row, col, player)

    assert board.is_full()
    assert Rules.check_draw(board, 8, 8)
    assert Rules.is_terminal(board, 8, 8)

    for row in range(board.size):
        for col in range(board.size):
            assert not Rules.check_win(board, row, col)
