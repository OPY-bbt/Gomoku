from collections import Counter
from dataclasses import dataclass
from functools import cached_property

from teacher.patterns import PatternType


@dataclass(frozen=True)
class PatternAnalysis:

    row: int
    col: int
    player: int

    horizontal: PatternType
    vertical: PatternType
    main_diagonal: PatternType
    anti_diagonal: PatternType

    @property
    def patterns(self) -> tuple[PatternType, ...]:

        return (
            self.horizontal,
            self.vertical,
            self.main_diagonal,
            self.anti_diagonal,
        )

    @cached_property
    def _counts(self) -> Counter[PatternType]:

        return Counter(self.patterns)

    def count(self, pattern: PatternType) -> int:

        return self._counts[pattern]

    @property
    def strongest(self) -> PatternType:

        return max(self.patterns)

    @property
    def has_five(self) -> bool:

        return self.count(PatternType.FIVE) > 0

    @property
    def four_count(self) -> int:

        return (
            self.count(PatternType.FOUR)
            + self.count(PatternType.OPEN_FOUR)
        )

    @property
    def open_three_count(self) -> int:

        return self.count(PatternType.OPEN_THREE)

    @property
    def is_double_three(self) -> bool:

        return self.open_three_count >= 2

    @property
    def is_double_four(self) -> bool:

        return self.four_count >= 2

    @property
    def is_four_three(self) -> bool:

        return (
            self.four_count >= 1
            and self.open_three_count >= 1
        )
