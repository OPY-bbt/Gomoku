from enum import IntEnum


class PatternType(IntEnum):
    """基础棋型分类，按照威胁等级排列。"""

    NONE = 0

    CLOSED_TWO = 1
    OPEN_TWO = 2

    CLOSED_THREE = 3
    OPEN_THREE = 4

    FOUR = 5
    OPEN_FOUR = 6

    FIVE = 7


PATTERN_SCORES: dict[PatternType, int] = {
    PatternType.NONE: 0,

    PatternType.CLOSED_TWO: 10,
    PatternType.OPEN_TWO: 50,

    PatternType.CLOSED_THREE: 100,
    PatternType.OPEN_THREE: 500,

    PatternType.FOUR: 1000,
    PatternType.OPEN_FOUR: 10000,

    PatternType.FIVE: 100000,
}


def get_pattern_score(pattern: PatternType) -> int:
    """获取指定棋型的启发式评分。"""

    return PATTERN_SCORES[pattern]
