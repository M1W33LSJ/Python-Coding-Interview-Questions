import pytest
from src.intersect import intersect


def test_basic():
    assert set(intersect([1, 2, 3, 4, 5], [0, 1, 3, 7])) == {1, 3}


def test_empty():
    assert intersect([], [1, 2]) == []
    assert intersect([], []) == []


def test_duplicates():
    assert set(intersect([1, 1, 2, 2], [2, 2, 3])) == {2}


def test_strings():
    assert set(intersect(["a", "b"], ["b", "c"])) == {"b"}
