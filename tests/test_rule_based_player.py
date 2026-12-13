import numpy as np
import pytest

from game.board import Board
from game.engine import GameEngine

from players.base import Player

from teacher.rule_based import RuleBasedPlayer


def test_player_interface():

    assert isinstance(
        RuleBasedPlayer(),
        Player,
    )


def test_empty_board():

    engine = GameEngine(size=9)

    teacher = RuleBasedPlayer()

    assert teacher.select_move(engine) == (4, 4)


def test_immediate_win():

    engine = GameEngine()

    for col in range(4):

        engine.board.place(
            4, col, Board.BLACK
        )

    teacher = RuleBasedPlayer()

    assert teacher.select_move(engine) == (4, 4)


def test_block_opponent_win():

    engine = GameEngine()

    for col in range(4):

        engine.board.place(
            4, col, Board.WHITE
        )

    teacher = RuleBasedPlayer()

    assert teacher.select_move(engine) == (4, 4)


def test_win_before_defense():

    engine = GameEngine()

    for col in range(4):

        engine.board.place(
            2, col, Board.BLACK
        )

        engine.board.place(
            6, col, Board.WHITE
        )

    teacher = RuleBasedPlayer()

    assert teacher.select_move(engine) == (2, 4)


def test_legal_move():

    engine = GameEngine()

    engine.step(4, 4)

    teacher = RuleBasedPlayer()

    move = teacher.select_move(engine)

    assert move in engine.legal_moves()


def test_no_state_mutation():

    engine = GameEngine()

    engine.step(4, 4)
    engine.step(3, 3)

    before = engine.board.grid.copy()

    history = engine.history.copy()

    current_player = engine.current_player

    teacher = RuleBasedPlayer()

    teacher.select_move(engine)

    assert np.array_equal(
        before,
        engine.board.grid,
    )

    assert engine.history == history

    assert engine.current_player == current_player


def test_no_legal_moves():

    engine = GameEngine()

    engine.done = True

    teacher = RuleBasedPlayer()

    with pytest.raises(RuntimeError):

        teacher.select_move(engine)


def test_invalid_defense_weight():

    with pytest.raises(ValueError):

        RuleBasedPlayer(defense_weight=-1)
