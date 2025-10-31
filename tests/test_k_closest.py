import pytest
from src.k_closest import k_closest


def test_example_case():
    points = [[2, -1], [3, 2], [4, 1], [-1, -1], [-2, 2]]
    expected = [[-1, -1], [2, -1], [-2, 2]]
    assert k_closest(points, 3) == expected


def test_k_zero():
    points = [[0, 0], [1, 1]]
    assert k_closest(points, 0) == []


def test_k_all():
    points = [[3,4],[0,0],[1,1]]
    # distances: 25,0,2 -> order should be [0,0],[1,1],[3,4]
    assert k_closest(points, 3) == [[0,0],[1,1],[3,4]]


def test_ties():
    points = [[1,1], [-1,-1], [1,-1], [-1,1]]  # all distance 2
    out = k_closest(points, 2)
    assert len(out) == 2
    for p in out:
        assert p in points


def test_negative_k_returns_empty():
    points = [[1,2],[3,4]]
    assert k_closest(points, -1) == []


def test_k_greater_than_len_raises():
    with pytest.raises(IndexError):
        k_closest([[1,1]], 2)
