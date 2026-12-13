from dataclasses import dataclass

from game.engine import GameEngine
from players.base import Player

from teacher.analysis import PatternAnalysis
from teacher.recognizer import PatternRecognizer
from teacher.evaluator import PatternEvaluator


@dataclass(frozen=True)
class MoveEvaluation:

    row: int
    col: int

    attack: PatternAnalysis
    defense: PatternAnalysis

    attack_score: int
    defense_score: int

    total_score: float
    center_distance: float


class RuleBasedPlayer(Player):

    def __init__(
        self,
        defense_weight: float = 1.2,
    ):

        if defense_weight < 0:
            raise ValueError(
                "Defense weight must be non-negative"
            )

        self.defense_weight = defense_weight

        self.recognizer = PatternRecognizer()

        self.evaluator = PatternEvaluator()

    def evaluate_move(
        self,
        engine: GameEngine,
        row: int,
        col: int,
    ) -> MoveEvaluation:

        board = engine.board

        player = engine.current_player

        opponent = 3 - player

        # 1. 进攻分析
        attack = self.recognizer.analyze(
            board,
            row,
            col,
            player,
        )

        # 2. 防守分析
        defense = self.recognizer.analyze(
            board,
            row,
            col,
            opponent,
        )

        # 3. 计算攻防评分
        attack_score = self.evaluator.evaluate(
            attack
        )

        defense_score = self.evaluator.evaluate(
            defense
        )

        # 4. 综合评分
        total_score = (
            attack_score
            + self.defense_weight * defense_score
        )

        # 5. 中心距离
        center = (board.size - 1) / 2

        center_distance = (
            abs(row - center)
            + abs(col - center)
        )

        return MoveEvaluation(
            row=row,
            col=col,
            attack=attack,
            defense=defense,
            attack_score=attack_score,
            defense_score=defense_score,
            total_score=total_score,
            center_distance=center_distance,
        )

    def evaluate_moves(
        self,
        engine: GameEngine,
    ) -> list[MoveEvaluation]:

        return [
            self.evaluate_move(engine, row, col)
            for row, col in engine.legal_moves()
        ]

    @staticmethod
    def _priority(
        move: MoveEvaluation,
    ) -> tuple[int, float, float]:

        if move.attack.has_five:

            tactical_priority = 2

        elif move.defense.has_five:

            tactical_priority = 1

        else:

            tactical_priority = 0

        return (
            tactical_priority,
            move.total_score,
            -move.center_distance,
        )

    def select_move(
        self,
        engine: GameEngine,
    ) -> tuple[int, int]:

        evaluations = self.evaluate_moves(engine)

        if not evaluations:

            raise RuntimeError(
                "No legal moves available"
            )

        best = max(
            evaluations,
            key=self._priority,
        )

        return best.row, best.col
