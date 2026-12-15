"""Mathematical bounds for ordered observations."""

from __future__ import annotations

import math
from typing import Final

from .core import Interval

__all__: Final[list[str]] = ["brunk_boyd_hawkins"]


def brunk_boyd_hawkins(
    mean: float,
    stddev: float,
    n: int,
) -> list[Interval[float]]:
    """Construct Brunk-Boyd-Hawkins bounds for ordered observations.

    Computes position-specific bounds for the order statistics of a sample
    given its arithmetic mean and population standard deviation (divisor n).

    Args:
        mean: Arithmetic mean of the observations.
        stddev: Population standard deviation, using divisor n.
        n: Sample size.

    Returns:
        A list of closed intervals, one for each order statistic, in
        non-decreasing order.

    Raises:
        TypeError: If ``n`` is not an integer.
        ValueError: If the inputs are non-finite, ``stddev`` is negative,
            or ``n`` is not greater than one.

    References:
        Jensen, S. T., and Styan, G. P. H. (1999).
        Some comments and a bibliography on the Laguerre-Samuelson
        inequality with extensions and applications in statistics
        and matrix theory. Analytic and Geometric Inequalities and
        Applications, 151-181.

    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Sample size n must be an integer.")

    if n <= 1:
        raise ValueError("Sample size n must be greater than one.")

    try:
        mean = float(mean)
        stddev = float(stddev)
    except (TypeError, ValueError, OverflowError) as exc:
        raise ValueError("Mean and standard deviation must be finite numbers.") from exc

    if not math.isfinite(mean):
        raise ValueError("Mean must be finite.")

    if not math.isfinite(stddev):
        raise ValueError("Standard deviation must be finite.")

    if stddev < 0:
        raise ValueError("Standard deviation must be non-negative.")

    if stddev == 0:
        return [
            Interval(mean, mean, left_closed=True, right_closed=True) for _ in range(n)
        ]

    endpoints = [
        (
            mean - stddev * math.sqrt(n - 1),
            mean - stddev / math.sqrt(n - 1),
        ),
    ]

    endpoints.extend(
        (
            mean - stddev * math.sqrt((k - 1) / (n - k + 1)),
            mean + stddev * math.sqrt((n - k) / k),
        )
        for k in range(n - 1, 1, -1)
    )

    endpoints.append(
        (
            mean + stddev / math.sqrt(n - 1),
            mean + stddev * math.sqrt(n - 1),
        ),
    )

    if any(not math.isfinite(endpoint) for pair in endpoints for endpoint in pair):
        raise OverflowError("Calculated bounds exceed floating-point range.")

    return [
        Interval(start, end, left_closed=True, right_closed=True)
        for start, end in endpoints
    ]
