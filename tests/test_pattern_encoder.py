import numpy as np
import pytest

from game.board import Board
from teacher.features import FeatureExtractor
from teacher.encoder import PatternEncoder


def test_black_encoding():

    features = np.array(
        [0, 1, 2, 3],
        dtype=np.uint8
    )

    result = PatternEncoder.encode(
        features,
        Board.BLACK
    )

    assert result.tolist() == [0, 1, 2, 3]


def test_white_encoding():

    features = np.array(
        [0, 1, 2, 3],
        dtype=np.uint8
    )

    result = PatternEncoder.encode(
        features,
        Board.WHITE
    )

    assert result.tolist() == [0, 2, 1, 3]


def test_color_symmetry():

    black_line = np.array(
        [0, 0, 1, 1, 1, 0, 0]
    )

    white_line = np.array(
        [0, 0, 2, 2, 2, 0, 0]
    )

    black_encoded = PatternEncoder.encode(
        black_line,
        Board.BLACK
    )

    white_encoded = PatternEncoder.encode(
        white_line,
        Board.WHITE
    )

    assert np.array_equal(
        black_encoded,
        white_encoded
    )


def test_multidimensional_encoding():

    features = np.array([
        [0, 1, 2],
        [3, 2, 1],
    ])

    result = PatternEncoder.encode(
        features,
        Board.WHITE
    )

    assert result.shape == (2, 3)

    assert result.tolist() == [
        [0, 2, 1],
        [3, 1, 2],
    ]


def test_output_dtype():

    features = np.array(
        [0, 1, 2, 3],
        dtype=np.int64
    )

    result = PatternEncoder.encode(
        features,
        Board.WHITE
    )

    assert result.dtype == np.uint8


def test_no_input_mutation():

    features = np.array([0, 1, 2, 3])

    before = features.copy()

    result = PatternEncoder.encode(
        features,
        Board.WHITE
    )

    assert np.array_equal(features, before)

    assert not np.shares_memory(
        features,
        result
    )


def test_invalid_player():

    features = np.array([0, 1, 2, 3])

    with pytest.raises(ValueError):

        PatternEncoder.encode(features, 5)


@pytest.mark.parametrize("value", [-1, 4, 255])
def test_invalid_feature_value(value):

    features = np.array([0, 1, value])

    with pytest.raises(ValueError):

        PatternEncoder.encode(
            features,
            Board.BLACK
        )


def test_invalid_dtype():

    features = np.array(
        [0.0, 1.0, 2.0]
    )

    with pytest.raises(ValueError):

        PatternEncoder.encode(
            features,
            Board.BLACK
        )


def test_to_string():

    line = np.array([0, 1, 1, 1, 0])

    assert (
        PatternEncoder.to_string(line)
        == "01110"
    )


def test_to_strings():

    features = np.array([
        [0, 1, 1, 0],
        [3, 1, 2, 0],
    ])

    assert PatternEncoder.to_strings(
        features
    ) == [
        "0110",
        "3120",
    ]


def test_invalid_string_dimension():

    features = np.zeros(
        (4, 9),
        dtype=np.uint8
    )

    with pytest.raises(ValueError):

        PatternEncoder.to_string(features)


def test_invalid_strings_dimension():

    line = np.array([0, 1, 2, 3])

    with pytest.raises(ValueError):

        PatternEncoder.to_strings(line)


def test_feature_extractor_integration():

    board = Board()

    board.place(4, 2, Board.WHITE)
    board.place(4, 3, Board.WHITE)

    extractor = FeatureExtractor()

    features = extractor.extract(
        board,
        4,
        4,
        virtual_player=Board.WHITE
    )

    encoded = PatternEncoder.encode(
        features,
        Board.WHITE
    )

    assert encoded.shape == (4, 9)

    assert encoded[0].tolist() == [
        0, 0, 1, 1, 1, 0, 0, 0, 0
    ]

    assert np.all(encoded[:, 4] == 1)

    assert board.is_empty(4, 4)
