
import numpy as np
import pytest

from game.board import Board


def test_initial_board():
    board = Board()

    assert board.grid.shape == (9, 9)
    assert board.grid.dtype == np.uint8
    assert np.all(board.grid == 0)


def test_place_stone():
    board = Board()

    board.place(4, 4, Board.BLACK)

    assert board.get(4, 4) == Board.BLACK


def test_occupied_position():
    board = Board()

    board.place(4, 4, Board.BLACK)

    with pytest.raises(ValueError):
        board.place(4, 4, Board.WHITE)


def test_out_of_bounds():
    board = Board()

    with pytest.raises(ValueError):
        board.place(-1, 4, Board.BLACK)

    with pytest.raises(ValueError):
        board.place(9, 4, Board.BLACK)


def test_invalid_player():
    board = Board()

    with pytest.raises(ValueError):
        board.place(4, 4, 3)


def test_legal_moves():
    board = Board()

    assert len(board.legal_moves()) == 81

    board.place(4, 4, Board.BLACK)

    assert len(board.legal_moves()) == 80
    assert (4, 4) not in board.legal_moves()


def test_clone():
    board = Board()
    board.place(4, 4, Board.BLACK)

    cloned = board.clone()
    cloned.place(4, 5, Board.WHITE)

    assert board.get(4, 5) == Board.EMPTY
    assert cloned.get(4, 5) == Board.WHITE


def test_reset():
    board = Board()
    board.place(4, 4, Board.BLACK)

    board.reset()

    assert np.all(board.grid == 0)


def test_full_board():
    board = Board()

    assert not board.is_full()

    board.grid.fill(Board.BLACK)

    assert board.is_full()
