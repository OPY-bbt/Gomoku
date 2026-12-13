from game.board import Board

from teacher.features import FeatureExtractor
from teacher.encoder import PatternEncoder
from teacher.matcher import PatternMatcher
from teacher.analysis import PatternAnalysis


class PatternRecognizer:

    def analyze(
        self,
        board: Board,
        row: int,
        col: int,
        player: int,
    ) -> PatternAnalysis:

        if player not in (Board.BLACK, Board.WHITE):
            raise ValueError("Invalid player")

        if not board.is_inside(row, col):
            raise ValueError("Invalid position")

        if not board.is_empty(row, col):
            raise ValueError("Position is occupied")

        # 1. 创建特征提取器
        extractor = FeatureExtractor(
            radius=board.size - 1
        )

        # 2. 提取四方向绝对特征
        features = extractor.extract(
            board,
            row,
            col,
            virtual_player=player,
        )

        # 3. 转换为相对视角编码
        encoded = PatternEncoder.encode(
            features,
            player,
        )

        # 4. 转换为一维字符串
        lines = PatternEncoder.to_strings(
            encoded
        )

        # 5. 分别识别四个方向的棋型
        patterns = [
            PatternMatcher.match(line)
            for line in lines
        ]

        # 6. 构建结构化分析结果
        return PatternAnalysis(
            row=row,
            col=col,
            player=player,
            horizontal=patterns[0],
            vertical=patterns[1],
            main_diagonal=patterns[2],
            anti_diagonal=patterns[3],
        )
