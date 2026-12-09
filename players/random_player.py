import random

from game.engine import GameEngine
from players.base import Player

class RandomPlayer(Player):

    def __init__(self, seed: int | None = None):
        self.rng = random.Random(seed)

    def select_move(
        self,
        engine: GameEngine
    ) -> tuple[int, int]:

        moves = engine.legal_moves()

        if not moves:
            raise RuntimeError("No legal moves available")

        return self.rng.choice(moves)
