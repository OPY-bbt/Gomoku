import pytest

from teacher.matcher import PatternMatcher
from teacher.patterns import PatternType


@pytest.mark.parametrize(
    "line, expected",
    [
        ("001111100", PatternType.FIVE),
        ("011111100", PatternType.FIVE),

        ("001111000", PatternType.OPEN_FOUR),

        ("021111000", PatternType.FOUR),
        ("031111000", PatternType.FOUR),
        ("001110100", PatternType.FOUR),
        ("001011100", PatternType.FOUR),

        ("001110000", PatternType.OPEN_THREE),
        ("000110100", PatternType.OPEN_THREE),

        ("021110000", PatternType.CLOSED_THREE),

        ("000110000", PatternType.OPEN_TWO),

        ("002110000", PatternType.CLOSED_TWO),

        ("000010000", PatternType.NONE),
        ("333313333", PatternType.NONE),
    ]
)
def test_pattern_matching(line, expected):

    assert PatternMatcher.match(line) == expected
