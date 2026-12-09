import pytest

from game.board import Board
from game.engine import GameEngine

from matches.runner import MatchRunner

from players.base import Player
from players.random_player import RandomPlayer


def test_match_finishes():

    runner = MatchRunner()

    result = runner.run(
        RandomPlayer(seed=42),
        RandomPlayer(seed=43)
    )

    assert result.winner in (
        Board.EMPTY,
        Board.BLACK,
        Board.WHITE
    )

    assert 9 <= result.move_count <= 81


def test_history_length():

    runner = MatchRunner()

    result = runner.run(
        RandomPlayer(seed=42),
        RandomPlayer(seed=43)
    )

    assert len(result.history) == result.move_count


def test_no_duplicate_moves():

    runner = MatchRunner()

    result = runner.run(
        RandomPlayer(seed=42),
        RandomPlayer(seed=43)
    )

    positions = [
        (row, col)
        for row, col, _ in result.history
    ]

    assert len(positions) == len(set(positions))


def test_player_alternation():

    runner = MatchRunner()

    result = runner.run(
        RandomPlayer(seed=42),
        RandomPlayer(seed=43)
    )

    for index, (_, _, player) in enumerate(
        result.history
    ):
        expected = 1 + index % 2

        assert player == expected


def test_reproducibility():

    runner = MatchRunner()

    result_a = runner.run(
        RandomPlayer(seed=42),
        RandomPlayer(seed=43)
    )

    result_b = runner.run(
        RandomPlayer(seed=42),
        RandomPlayer(seed=43)
    )

    assert result_a.history == result_b.history
    assert result_a.winner == result_b.winner
    assert result_a.move_count == result_b.move_count


def test_replay():

    runner = MatchRunner()

    result = runner.run(
        RandomPlayer(seed=42),
        RandomPlayer(seed=43)
    )

    engine = GameEngine(
        size=result.board_size
    )

    for row, col, player in result.history:

        assert engine.current_player == player

        engine.step(row, col)

    assert engine.done
    assert engine.winner == result.winner
    assert engine.move_count == result.move_count


def test_invalid_player_move():

    class InvalidPlayer(Player):

        def select_move(self, engine):
            return -1, -1

    runner = MatchRunner()

    with pytest.raises(ValueError):

        runner.run(
            InvalidPlayer(),
            RandomPlayer(seed=43)
        )


def test_multiple_games():

    runner = MatchRunner()

    black = RandomPlayer(seed=42)
    white = RandomPlayer(seed=43)

    for _ in range(100):

        result = runner.run(black, white)

        assert result.winner in (0, 1, 2)
        assert 9 <= result.move_count <= 81
        assert len(result.history) == result.move_count
