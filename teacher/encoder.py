import numpy as np

from game.board import Board


class PatternEncoder:
    """将绝对棋盘编码转换为相对视角编码。"""

    EMPTY = 0
    OWN = 1
    OPPONENT = 2
    BOUNDARY = 3

    _BLACK_LUT = np.array(
        [0, 1, 2, 3],
        dtype=np.uint8
    )

    _WHITE_LUT = np.array(
        [0, 2, 1, 3],
        dtype=np.uint8
    )

    @staticmethod
    def _validate(features: np.ndarray) -> None:

        if not np.issubdtype(
            features.dtype,
            np.integer
        ):
            raise ValueError(
                "Features must contain integers"
            )

        if np.any(features < 0) or np.any(features > 3):
            raise ValueError(
                "Invalid feature value"
            )

    @classmethod
    def encode(
        cls,
        features: np.ndarray,
        player: int
    ) -> np.ndarray:
        """将绝对编码转换为指定玩家的相对编码。"""

        if player not in (Board.BLACK, Board.WHITE):
            raise ValueError("Invalid player")

        cls._validate(features)

        lut = (
            cls._BLACK_LUT
            if player == Board.BLACK
            else cls._WHITE_LUT
        )

        return lut[features]

    @classmethod
    def to_string(
        cls,
        line: np.ndarray
    ) -> str:
        """将一维棋型序列转换为字符串。"""

        if line.ndim != 1:
            raise ValueError("Expected a 1D array")

        cls._validate(line)

        return "".join(
            str(int(value))
            for value in line
        )

    @classmethod
    def to_strings(
        cls,
        features: np.ndarray
    ) -> list[str]:
        """将二维特征矩阵转换为字符串列表。"""

        if features.ndim != 2:
            raise ValueError("Expected a 2D array")

        return [
            cls.to_string(line)
            for line in features
        ]
