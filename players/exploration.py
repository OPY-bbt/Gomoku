import random

from dataclasses import dataclass

from game.engine import GameEngine
from players.base import Player


@dataclass(frozen=True)
class MoveDecision:

    teacher_move: tuple[int, int]

    executed_move: tuple[int, int]

    explored: bool

    @property
    def deviated(self) -> bool:

        return self.teacher_move != self.executed_move


class ExplorationPlayer(Player):

    def __init__(
        self,
        base_player: Player,
        epsilon: float = 0.1,
        seed: int | None = None,
    ):

        if not 0 <= epsilon <= 1:
            raise ValueError(
                "Epsilon must be between 0 and 1"
            )

        self.base_player = base_player

        self.epsilon = epsilon

        self.rng = random.Random(seed)

    def decide(
        self,
        engine: GameEngine,
    ) -> MoveDecision:

        legal_moves = engine.legal_moves()

        if not legal_moves:
            raise RuntimeError(
                "No legal moves available"
            )

        # 1. 获取教师推荐动作
        teacher_move = self.base_player.select_move(
            engine
        )

        # 2. 判断是否探索
        explored = (
            self.rng.random() < self.epsilon
        )

        # 3. 选择实际执行动作
        if explored:

            executed_move = self.rng.choice(
                legal_moves
            )

        else:

            executed_move = teacher_move

        # 4. 返回完整决策信息
        return MoveDecision(
            teacher_move=teacher_move,
            executed_move=executed_move,
            explored=explored,
        )

    def select_move(
        self,
        engine: GameEngine,
    ) -> tuple[int, int]:

        decision = self.decide(engine)

        return decision.executed_move
