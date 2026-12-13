from teacher.analysis import PatternAnalysis
from teacher.patterns import get_pattern_score


class PatternEvaluator:

    DOUBLE_FOUR_BONUS = 20000
    FOUR_THREE_BONUS = 5000
    DOUBLE_THREE_BONUS = 2000

    def evaluate(
        self,
        analysis: PatternAnalysis,
    ) -> int:

        score = sum(
            get_pattern_score(pattern)
            for pattern in analysis.patterns
        )

        if analysis.is_double_four:

            score += self.DOUBLE_FOUR_BONUS

        elif analysis.is_four_three:

            score += self.FOUR_THREE_BONUS

        elif analysis.is_double_three:

            score += self.DOUBLE_THREE_BONUS

        return score
