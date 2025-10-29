import pytest
from src.max_of_three import max_of_three


def test_examples():
    # Provided examples
    assert max_of_three([1, 3, 4, 5]) == 60
    assert max_of_three([-2, -4, 5, 3]) == 40


def test_order_independence():
    # Different order should not affect result
    assert max_of_three([5, 4, 3, 1]) == 60
    assert max_of_three([3, 5, -2, -4]) == 40


def test_with_zeros_and_negatives():
    # Zero present
    assert max_of_three([0, -1, -2, -3]) == 0
    # Mix of negatives where two negatives produce positive
    assert max_of_three([-10, -10, 1, 2, 3]) == 300


def test_duplicates():
    assert max_of_three([2, 2, 2, 2]) == 8


def test_length_error():
    with pytest.raises(ValueError):
        max_of_three([1, 2])
