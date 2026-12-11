from teacher.patterns import (
    PatternType,
    PATTERN_SCORES,
    get_pattern_score,
)


def test_pattern_count():
    assert len(PatternType) == 8


def test_pattern_order():
    assert (
        PatternType.NONE
        < PatternType.CLOSED_TWO
        < PatternType.OPEN_TWO
        < PatternType.CLOSED_THREE
        < PatternType.OPEN_THREE
        < PatternType.FOUR
        < PatternType.OPEN_FOUR
        < PatternType.FIVE
    )


def test_all_patterns_have_scores():
    assert set(PATTERN_SCORES) == set(PatternType)


def test_none_score():
    assert get_pattern_score(PatternType.NONE) == 0


def test_five_has_highest_score():
    assert get_pattern_score(PatternType.FIVE) == max(
        PATTERN_SCORES.values()
    )


def test_scores_are_increasing():
    patterns = sorted(PatternType)

    scores = [
        get_pattern_score(pattern)
        for pattern in patterns
    ]

    assert all(
        a < b
        for a, b in zip(scores, scores[1:])
    )
