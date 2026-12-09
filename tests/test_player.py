
import pytest

from game.engine import GameEngine
from players.base import Player
from players.human import HumanPlayer


def test_abstract_player():
    with pytest.raises(TypeError):
        Player()


def test_incomplete_player():

    class IncompletePlayer(Player):
        pass

    with pytest.raises(TypeError):
        IncompletePlayer()


def test_human_player_inheritance():
    player = HumanPlayer()

    assert isinstance(player, Player)


def test_human_player_select_move(monkeypatch):
    engine = GameEngine()
    player = HumanPlayer()

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "4 5"
    )

    move = player.select_move(engine)

    assert move == (4, 5)


def test_human_player_invalid_input(monkeypatch):
    engine = GameEngine()
    player = HumanPlayer()

    inputs = iter([
        "abc",
        "4",
        "4 4 4",
        "4 5"
    ])

    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(inputs)
    )

    move = player.select_move(engine)

    assert move == (4, 5)


def test_player_does_not_modify_engine(monkeypatch):
    engine = GameEngine()
    player = HumanPlayer()

    monkeypatch.setattr(
        "builtins.input",
        lambda _: "4 4"
    )

    move = player.select_move(engine)

    assert move == (4, 4)
    assert engine.move_count == 0
    assert engine.board.is_empty(4, 4)
    assert engine.current_player == 1
    assert not engine.done
    assert engine.winner is None
