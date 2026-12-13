from teacher.patterns import PatternType


class PatternMatcher:

    EMPTY = "0"
    OWN = "1"
    OPPONENT = "2"
    BOUNDARY = "3"

    WIN_LENGTH = 5

    @staticmethod
    def _place(line: str, index: int) -> str:

        return (
            line[:index]
            + "1"
            + line[index + 1:]
        )

    @classmethod
    def _windows(
        cls,
        line: str,
        anchors: tuple[int, ...]
    ):

        for start in range(
            len(line) - cls.WIN_LENGTH + 1
        ):

            end = start + cls.WIN_LENGTH

            if not all(
                start <= anchor < end
                for anchor in anchors
            ):
                continue

            yield start, line[start:end]

    @classmethod
    def _winning_moves(
        cls,
        line: str,
        anchors: tuple[int, ...]
    ) -> set[int]:

        moves = set()

        for start, window in cls._windows(
            line,
            anchors
        ):

            if (
                window.count(cls.OWN) == 4
                and window.count(cls.EMPTY) == 1
            ):

                index = start + window.index(
                    cls.EMPTY
                )

                moves.add(index)

        return moves

    @classmethod
    def _has_five(
        cls,
        line: str,
        anchors: tuple[int, ...]
    ) -> bool:

        return any(
            window == "11111"
            for _, window in cls._windows(
                line,
                anchors
            )
        )

    @classmethod
    def _four_type(
        cls,
        line: str,
        anchors: tuple[int, ...]
    ) -> PatternType:

        if cls._has_five(line, anchors):

            return PatternType.FIVE

        winning_moves = cls._winning_moves(
            line,
            anchors
        )

        count = len(winning_moves)

        if count >= 2:

            return PatternType.OPEN_FOUR

        if count == 1:

            return PatternType.FOUR

        return PatternType.NONE

    @classmethod
    def _candidate_moves(
        cls,
        line: str,
        anchors: tuple[int, ...]
    ) -> set[int]:

        moves = set()

        for start, window in cls._windows(
            line,
            anchors
        ):

            if (
                cls.OPPONENT in window
                or cls.BOUNDARY in window
            ):
                continue

            for offset, value in enumerate(window):

                if value == cls.EMPTY:

                    moves.add(start + offset)

        return moves

    @classmethod
    def _three_type(
        cls,
        line: str,
        anchors: tuple[int, ...]
    ) -> PatternType:

        best = PatternType.NONE

        for index in cls._candidate_moves(
            line,
            anchors
        ):

            next_line = cls._place(
                line,
                index
            )

            next_anchors = anchors + (index,)

            pattern = cls._four_type(
                next_line,
                next_anchors
            )

            if pattern == PatternType.OPEN_FOUR:

                return PatternType.OPEN_THREE

            if pattern == PatternType.FOUR:

                best = PatternType.CLOSED_THREE

        return best

    @classmethod
    def _two_type(
        cls,
        line: str,
        anchors: tuple[int, ...]
    ) -> PatternType:

        best = PatternType.NONE

        for index in cls._candidate_moves(
            line,
            anchors
        ):

            next_line = cls._place(
                line,
                index
            )

            next_anchors = anchors + (index,)

            pattern = cls._three_type(
                next_line,
                next_anchors
            )

            if pattern == PatternType.OPEN_THREE:

                return PatternType.OPEN_TWO

            if pattern == PatternType.CLOSED_THREE:

                best = PatternType.CLOSED_TWO

        return best

    @classmethod
    def match(
        cls,
        line: str,
        center: int | None = None
    ) -> PatternType:

        if not line:
            raise ValueError("Empty line")

        if any(
            value not in "0123"
            for value in line
        ):
            raise ValueError("Invalid pattern value")

        if center is None:

            if len(line) % 2 == 0:
                raise ValueError(
                    "Expected an odd-length line"
                )

            center = len(line) // 2

        if not 0 <= center < len(line):
            raise ValueError("Invalid center")

        if line[center] != cls.OWN:
            raise ValueError(
                "Center must be an own stone"
            )

        anchors = (center,)

        pattern = cls._four_type(
            line,
            anchors
        )

        if pattern != PatternType.NONE:
            return pattern

        pattern = cls._three_type(
            line,
            anchors
        )

        if pattern != PatternType.NONE:
            return pattern

        return cls._two_type(
            line,
            anchors
        )
