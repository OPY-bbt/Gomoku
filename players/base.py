
from abc import ABC, abstractmethod

from game.engine import GameEngine


class Player(ABC):

    @abstractmethod
    def select_move(
        self,
        engine: GameEngine
    ) -> tuple[int, int]:
        """根据当前游戏状态选择落子位置。

        不应修改传入的游戏状态。
        """
        raise NotImplementedError
