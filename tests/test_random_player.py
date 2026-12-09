
import pytest

from game.board import Board
from game.engine import GameEngine
from players.base import Player
from players.random_player import RandomPlayer

def test_random_player_inheritance():
    player = RandomPlayer()

    assert isinstance(player, Player)

def test_select_legal_move():
    engine = GameEngine()
    player = RandomPlayer(seed=42)

    move = player.select_move(engine)

    assert move in engine.legal_moves()

def test_occupied_positions_excluded():
    engine = GameEngine()
    player = RandomPlayer(seed=42)

    engine.step(4, 4)
    engine.step(4, 5)

    for _ in range(100):
        row, col = player.select_move(engine)

        assert engine.board.is_empty(row, col)

def test_same_seed_same_sequence():
    engine = GameEngine()

    player_a = RandomPlayer(seed=42)
    player_b = RandomPlayer(seed=42)

    moves_a = [
        player_a.select_move(engine)
        for _ in range(20)
    ]

    moves_b = [
        player_b.select_move(engine)
        for _ in range(20)
    ]

    assert moves_a == moves_b

def test_independent_random_state():
    engine = GameEngine()

    player_a = RandomPlayer(seed=42)
    player_b = RandomPlayer(seed=42)

    first_move = player_a.select_move(engine)

    for _ in range(100):
        player_a.select_move(engine)

    assert player_b.select_move(engine) == first_move

def test_no_state_mutation():
    engine = GameEngine()
    player = RandomPlayer(seed=42)

    player.select_move(engine)

    assert engine.move_count == 0
    assert engine.current_player == Board.BLACK
    assert len(engine.legal_moves()) == 81
    assert engine.winner is None
    assert not engine.done

def test_no_legal_moves():
    engine = GameEngine()
    player = RandomPlayer(seed=42)

    for col in range(4):
        engine.step(4, col)
        engine.step(5, col)

    engine.step(4, 4)

    assert engine.done

    with pytest.raises(RuntimeError):
        player.select_move(engine)
