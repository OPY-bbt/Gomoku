import pytest

from game.engine import GameEngine

from players.base import Player
from players.exploration import ExplorationPlayer


class FixedPlayer(Player):

    def select_move(
        self,
        engine: GameEngine,
    ) -> tuple[int, int]:

        return engine.legal_moves()[0]


def test_no_exploration():

    engine = GameEngine()

    player = ExplorationPlayer(
        FixedPlayer(),
        epsilon=0,
        seed=42,
    )

    decision = player.decide(engine)

    assert decision.explored is False

    assert decision.teacher_move == (0, 0)

    assert decision.executed_move == (0, 0)

    assert decision.deviated is False


def test_full_exploration():

    engine = GameEngine()

    player = ExplorationPlayer(
        FixedPlayer(),
        epsilon=1,
        seed=42,
    )

    decision = player.decide(engine)

    assert decision.explored is True

    assert decision.teacher_move == (0, 0)

    assert decision.executed_move in engine.legal_moves()


def test_legal_moves():

    engine = GameEngine()

    engine.step(4, 4)

    player = ExplorationPlayer(
        FixedPlayer(),
        epsilon=1,
        seed=42,
    )

    for _ in range(100):

        move = player.select_move(engine)

        assert move in engine.legal_moves()


def test_reproducibility():

    engine = GameEngine()

    player1 = ExplorationPlayer(
        FixedPlayer(),
        epsilon=0.5,
        seed=42,
    )

    player2 = ExplorationPlayer(
        FixedPlayer(),
        epsilon=0.5,
        seed=42,
    )

    for _ in range(100):

        assert (
            player1.decide(engine)
            == player2.decide(engine)
        )


def test_no_state_mutation():

    engine = GameEngine()

    player = ExplorationPlayer(
        FixedPlayer(),
        epsilon=0.5,
        seed=42,
    )

    player.decide(engine)

    assert engine.move_count == 0

    assert len(engine.legal_moves()) == 81


@pytest.mark.parametrize(
    "epsilon",
    [-0.1, 1.1],
)
def test_invalid_epsilon(epsilon):

    with pytest.raises(ValueError):

        ExplorationPlayer(
            FixedPlayer(),
            epsilon=epsilon,
        )


def test_no_legal_moves():

    engine = GameEngine()

    engine.done = True

    player = ExplorationPlayer(
        FixedPlayer()
    )

    with pytest.raises(RuntimeError):

        player.decide(engine)
