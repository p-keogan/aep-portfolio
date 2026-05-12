"""Tests for MovingAverage."""

import pytest

from aep_portfolio import MovingAverage


def test_basic_average_when_window_not_full() -> None:
    """Three values in a window of size 3: the mean of all three."""
    ma = MovingAverage(window_size=3)
    for v in (1, 2, 3):
        ma.add(v)
    assert ma.value == 2.0


def test_window_slides_when_exceeded() -> None:
    """When more values are added than window_size, oldest fall off."""
    ma = MovingAverage(window_size=3)
    for v in (1, 2, 3, 4):
        ma.add(v)
    # Window is now [2, 3, 4]; mean = 3.0
    assert ma.value == 3.0


def test_empty_window_returns_none() -> None:
    """Before any values are added, .value is None."""
    ma = MovingAverage(window_size=5)
    assert ma.value is None
    assert len(ma) == 0


def test_invalid_window_size_raises() -> None:
    """Window size must be a positive integer."""
    with pytest.raises(ValueError):
        MovingAverage(window_size=0)
    with pytest.raises(ValueError):
        MovingAverage(window_size=-1)
