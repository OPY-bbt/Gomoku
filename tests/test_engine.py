
import pytest

from game.board import Board
from game.engine import GameEngine


def test_initial_state():
    engine = GameEngine()

    assert engine.current_player == Board.BLACK
    assert engine.winner is None
    assert not engine.done
    assert engine.move_count == 0
    assert len(engine.legal_moves()) == 81


def test_player_switch():
    engine = GameEngine()

    engine.step(4, 4)

    assert engine.current_player == Board.WHITE
    assert engine.board.get(4, 4) == Board.BLACK

    engine.step(4, 5)

    assert engine.current_player == Board.BLACK
    assert engine.board.get(4, 5) == Board.WHITE


def test_history():
    engine = GameEngine()

    engine.step(4, 4)
    engine.step(4, 5)

    assert engine.history == [
        (4, 4, Board.BLACK),
        (4, 5, Board.WHITE)
    ]

    assert engine.move_count == 2


def test_invalid_move():
    engine = GameEngine()

    engine.step(4, 4)

    with pytest.raises(ValueError):
        engine.step(4, 4)

    assert engine.move_count == 1
    assert engine.current_player == Board.WHITE


def test_out_of_bounds():
    engine = GameEngine()

    with pytest.raises(ValueError):
        engine.step(-1, 4)

    assert engine.move_count == 0
    assert engine.current_player == Board.BLACK


def create_finished_game():
    engine = GameEngine()

    for col in range(4):
        engine.step(4, col)
        engine.step(5, col)

    engine.step(4, 4)

    return engine


def test_black_win():
    engine = create_finished_game()

    assert engine.done
    assert engine.winner == Board.BLACK
    assert engine.move_count == 9


def test_white_win():
    engine = GameEngine()

    for col in range(5):
        engine.step(4, col * 2)
        engine.step(5, col)

    assert engine.done
    assert engine.winner == Board.WHITE
    assert engine.move_count == 10


def test_move_after_game_over():
    engine = create_finished_game()

    with pytest.raises(RuntimeError):
        engine.step(8, 8)

    assert engine.move_count == 9


def test_no_legal_moves_after_game_over():
    engine = create_finished_game()

    assert engine.legal_moves() == []


def test_reset():
    engine = create_finished_game()

    engine.reset()

    assert not engine.done
    assert engine.winner is None
    assert engine.current_player == Board.BLACK
    assert engine.move_count == 0
    assert len(engine.legal_moves()) == 81


def test_clone():
    engine = GameEngine()
    engine.step(4, 4)

    cloned = engine.clone()

    assert cloned.current_player == engine.current_player
    assert cloned.history == engine.history

    cloned.step(4, 5)

    assert engine.board.get(4, 5) == Board.EMPTY
    assert cloned.board.get(4, 5) == Board.WHITE

    assert engine.move_count == 1
    assert cloned.move_count == 2


def test_draw():
    engine = GameEngine()

    black_moves = []
    white_moves = []

    for row in range(9):
        for col in range(9):
            player = 1 + ((row + col // 2) % 2)

            if player == Board.BLACK:
                black_moves.append((row, col))
            else:
                white_moves.append((row, col))

    for black, white in zip(black_moves, white_moves):
        engine.step(*black)
        engine.step(*white)

    engine.step(*black_moves[-1])

    assert engine.done
    assert engine.winner == Board.EMPTY
    assert engine.move_count == 81
    assert engine.legal_moves() == []
