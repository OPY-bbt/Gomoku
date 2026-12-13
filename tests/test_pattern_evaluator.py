from teacher.analysis import PatternAnalysis
from teacher.patterns import PatternType
from teacher.evaluator import PatternEvaluator


def create_analysis(*patterns):

    values = list(patterns)

    while len(values) < 4:

        values.append(PatternType.NONE)

    return PatternAnalysis(
        row=4,
        col=4,
        player=1,
        horizontal=values[0],
        vertical=values[1],
        main_diagonal=values[2],
        anti_diagonal=values[3],
    )


def test_none():

    analysis = create_analysis()

    assert PatternEvaluator().evaluate(analysis) == 0


def test_open_four():

    analysis = create_analysis(
        PatternType.OPEN_FOUR
    )

    assert PatternEvaluator().evaluate(analysis) == 10000


def test_double_three():

    analysis = create_analysis(
        PatternType.OPEN_THREE,
        PatternType.OPEN_THREE,
    )

    assert PatternEvaluator().evaluate(analysis) == 3000


def test_double_four():

    analysis = create_analysis(
        PatternType.FOUR,
        PatternType.FOUR,
    )

    assert PatternEvaluator().evaluate(analysis) == 22000


def test_four_three():

    analysis = create_analysis(
        PatternType.FOUR,
        PatternType.OPEN_THREE,
    )

    assert PatternEvaluator().evaluate(analysis) == 6500


def test_highest_combination_bonus():

    analysis = create_analysis(
        PatternType.FOUR,
        PatternType.FOUR,
        PatternType.OPEN_THREE,
        PatternType.OPEN_THREE,
    )

    assert PatternEvaluator().evaluate(analysis) == 23000
