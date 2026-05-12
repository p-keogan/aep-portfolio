"""Fixed-window moving average."""

from __future__ import annotations

from collections import deque
from statistics import mean


class MovingAverage:
    """Moving average over the last ``window_size`` values added.

    Example:
        >>> ma = MovingAverage(window_size=3)
        >>> for v in (1, 2, 3):
        ...     ma.add(v)
        >>> ma.value
        2.0
        >>> ma.add(4)  # oldest value (1) falls out of the window
        >>> ma.value
        3.0
    """

    def __init__(self, window_size: int) -> None:
        """Initialise with a fixed window size.

        Args:
            window_size: Maximum number of values to retain. Must be positive.

        Raises:
            ValueError: If ``window_size`` is not a positive integer.
        """
        if window_size <= 0:
            raise ValueError(f"window_size must be a positive integer, got {window_size}")
        self._window: deque[float] = deque(maxlen=window_size)

    def add(self, value: float) -> None:
        """Add a value to the window; oldest is dropped if window is full."""
        self._window.append(value)

    @property
    def value(self) -> float | None:
        """Current moving average, or ``None`` if no values have been added."""
        if not self._window:
            return None
        return mean(self._window)

    def __len__(self) -> int:
        """Number of values currently in the window."""
        return len(self._window)
