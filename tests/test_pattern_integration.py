import pytest

from game.board import Board
from teacher.patterns import PatternType
from teacher.recognizer import PatternRecognizer


@pytest.mark.parametrize(
    "line, expected",
    [
        ("001111100", PatternType.FIVE),
        ("001111000", PatternType.OPEN_FOUR),
        ("021111000", PatternType.FOUR),
        ("001110100", PatternType.FOUR),
        ("001110000", PatternType.OPEN_THREE),
        ("000110100", PatternType.OPEN_THREE),
        ("021110000", PatternType.CLOSED_THREE),
        ("000110000", PatternType.OPEN_TWO),
        ("002110000", PatternType.CLOSED_TWO),
        ("000010000", PatternType.NONE),
    ]
)
@pytest.mark.parametrize(
    "player",
    [Board.BLACK, Board.WHITE]
)
def test_horizontal_patterns(line, expected, player):

    board = Board(size=9)

    opponent = 3 - player

    center = 4

    for col, value in enumerate(line):

        # 中心位置由识别器虚拟落子
        if col == center:
            continue

        if value == "1":
            board.place(4, col, player)

        elif value == "2":
            board.place(4, col, opponent)

    recognizer = PatternRecognizer()

    result = recognizer.analyze(
        board,
        row=4,
        col=center,
        player=player,
    )

    assert result.horizontal == expected

def test_left_boundary_four():

    board = Board(size=9)

    for col in (0, 1, 2):
        board.place(4, col, Board.BLACK)

    result = PatternRecognizer().analyze(
        board,
        row=4,
        col=3,
        player=Board.BLACK,
    )

    assert result.horizontal == PatternType.FOUR

def test_right_boundary_four():

    board = Board(size=9)

    for col in (6, 7, 8):
        board.place(4, col, Board.BLACK)

    result = PatternRecognizer().analyze(
        board,
        row=4,
        col=5,
        player=Board.BLACK,
    )

    assert result.horizontal == PatternType.FOUR

def test_corner_diagonal_four():

    board = Board(size=9)

    for index in (1, 2, 3):
        board.place(
            index,
            index,
            Board.BLACK,
        )

    result = PatternRecognizer().analyze(
        board,
        row=0,
        col=0,
        player=Board.BLACK,
    )

    assert result.main_diagonal == PatternType.FOUR

def test_double_three():

    board = Board()

    positions = [
        (4, 2),
        (4, 3),
        (2, 4),
        (3, 4),
    ]

    for row, col in positions:
        board.place(row, col, Board.BLACK)

    result = PatternRecognizer().analyze(
        board, 4, 4, Board.BLACK
    )

    assert result.horizontal == PatternType.OPEN_THREE
    assert result.vertical == PatternType.OPEN_THREE

    assert result.open_three_count == 2
    assert result.is_double_three

def test_double_four():

    board = Board()

    black_positions = [
        (4, 1),
        (4, 2),
        (4, 3),
        (1, 4),
        (2, 4),
        (3, 4),
    ]

    for row, col in black_positions:
        board.place(row, col, Board.BLACK)

    board.place(4, 0, Board.WHITE)
    board.place(0, 4, Board.WHITE)

    result = PatternRecognizer().analyze(
        board, 4, 4, Board.BLACK
    )

    assert result.horizontal == PatternType.FOUR
    assert result.vertical == PatternType.FOUR

    assert result.four_count == 2
    assert result.is_double_four

def test_four_three():

    board = Board()

    black_positions = [
        (4, 1),
        (4, 2),
        (4, 3),
        (2, 4),
        (3, 4),
    ]

    for row, col in black_positions:
        board.place(row, col, Board.BLACK)

    board.place(4, 0, Board.WHITE)

    result = PatternRecognizer().analyze(
        board, 4, 4, Board.BLACK
    )

    assert result.horizontal == PatternType.FOUR
    assert result.vertical == PatternType.OPEN_THREE

    assert result.is_four_three
    assert not result.is_double_four
    assert not result.is_double_three
