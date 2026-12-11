import numpy as np
import pytest

from game.board import Board
from teacher.features import FeatureExtractor


def test_window_size():

    extractor = FeatureExtractor(radius=4)

    assert extractor.window_size == 9


def test_feature_shape():

    board = Board()
    extractor = FeatureExtractor()

    features = extractor.extract(board, 4, 4)

    assert features.shape == (4, 9)
    assert features.dtype == np.uint8


def test_empty_board():

    board = Board()
    extractor = FeatureExtractor()

    features = extractor.extract(board, 4, 4)

    assert np.all(features == Board.EMPTY)


@pytest.mark.parametrize(
    "dr, dc",
    [
        (0, 1),
        (1, 0),
        (1, 1),
        (1, -1),
    ]
)
def test_extract_direction(dr, dc):

    board = Board()
    extractor = FeatureExtractor()

    for offset in (-2, -1, 0, 1, 2):

        board.place(
            4 + offset * dr,
            4 + offset * dc,
            Board.BLACK
        )

    line = extractor.extract_line(
        board, 4, 4, dr, dc
    )

    assert line.tolist() == [
        0, 0, 1, 1, 1, 1, 1, 0, 0
    ]


def test_boundary_padding():

    board = Board()
    extractor = FeatureExtractor()

    line = extractor.extract_line(
        board, 0, 0, 0, 1
    )

    assert line.tolist() == [
        3, 3, 3, 3, 0, 0, 0, 0, 0
    ]


def test_anti_diagonal_at_corner():

    board = Board()
    extractor = FeatureExtractor()

    line = extractor.extract_line(
        board, 0, 0, 1, -1
    )

    assert line.tolist() == [
        3, 3, 3, 3, 0, 3, 3, 3, 3
    ]


def test_virtual_placement():

    board = Board()
    extractor = FeatureExtractor()

    features = extractor.extract(
        board,
        4,
        4,
        virtual_player=Board.BLACK
    )

    assert np.all(features[:, 4] == Board.BLACK)


def test_virtual_white_placement():

    board = Board()
    extractor = FeatureExtractor()

    features = extractor.extract(
        board,
        4,
        4,
        virtual_player=Board.WHITE
    )

    assert np.all(features[:, 4] == Board.WHITE)


def test_no_board_mutation():

    board = Board()
    extractor = FeatureExtractor()

    before = board.grid.copy()

    extractor.extract(
        board,
        4,
        4,
        virtual_player=Board.BLACK
    )

    assert np.array_equal(board.grid, before)


def test_occupied_virtual_position():

    board = Board()
    extractor = FeatureExtractor()

    board.place(4, 4, Board.BLACK)

    with pytest.raises(ValueError):

        extractor.extract(
            board,
            4,
            4,
            virtual_player=Board.WHITE
        )


def test_invalid_center():

    board = Board()
    extractor = FeatureExtractor()

    with pytest.raises(ValueError):

        extractor.extract(board, -1, 4)


def test_invalid_player():

    board = Board()
    extractor = FeatureExtractor()

    with pytest.raises(ValueError):

        extractor.extract(
            board, 4, 4, virtual_player=5
        )


def test_invalid_direction():

    board = Board()
    extractor = FeatureExtractor()

    with pytest.raises(ValueError):

        extractor.extract_line(
            board, 4, 4, 0, 0
        )


def test_custom_radius():

    board = Board()
    extractor = FeatureExtractor(radius=2)

    features = extractor.extract(board, 4, 4)

    assert features.shape == (4, 5)


def test_invalid_radius():

    with pytest.raises(ValueError):

        FeatureExtractor(radius=-1)
