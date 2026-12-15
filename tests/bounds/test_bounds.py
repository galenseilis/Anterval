import math

import pytest

from anterval import Interval, brunk_boyd_hawkins


def test_returns_one_interval_per_observation() -> None:
    bounds = brunk_boyd_hawkins(mean=5.0, stddev=2.0, n=10)

    assert len(bounds) == 10
    assert all(isinstance(bound, Interval) for bound in bounds)


@pytest.mark.parametrize("n", [2, 3, 30])
def test_sample_sizes(n: int) -> None:
    bounds = brunk_boyd_hawkins(mean=5.0, stddev=2.0, n=n)

    assert len(bounds) == n
    assert all(bound.start <= bound.end for bound in bounds)


def test_zero_standard_deviation() -> None:
    bounds = brunk_boyd_hawkins(mean=5.0, stddev=0.0, n=5)

    assert bounds == [Interval(5.0, 5.0, True, True)] * 5


def test_intervals_are_closed() -> None:
    bounds = brunk_boyd_hawkins(mean=5.0, stddev=2.0, n=10)

    assert all(bound.left_closed for bound in bounds)
    assert all(bound.right_closed for bound in bounds)


def test_bounds_are_symmetric() -> None:
    mean = 5.0
    stddev = 2.0
    n = 10

    bounds = brunk_boyd_hawkins(mean=mean, stddev=stddev, n=n)

    for i in range(n):
        lower = bounds[i]
        upper = bounds[n - i - 1]

        assert lower.start == pytest.approx(2 * mean - upper.end)
        assert lower.end == pytest.approx(2 * mean - upper.start)


def test_first_and_last_bounds() -> None:
    mean = 5.0
    stddev = 2.0
    n = 10

    bounds = brunk_boyd_hawkins(mean=mean, stddev=stddev, n=n)

    assert bounds[0].start == pytest.approx(mean - stddev * math.sqrt(n - 1))
    assert bounds[0].end == pytest.approx(mean - stddev / math.sqrt(n - 1))

    assert bounds[-1].start == pytest.approx(mean + stddev / math.sqrt(n - 1))
    assert bounds[-1].end == pytest.approx(mean + stddev * math.sqrt(n - 1))


def test_original_example() -> None:
    bounds = brunk_boyd_hawkins(
        mean=83 / 30,
        stddev=math.sqrt(2021 / 870),
        n=30,
    )

    assert len(bounds) == 30
    assert bounds[0].start == pytest.approx(-5.441053276573762)
    assert bounds[0].end == pytest.approx(2.483641841037686)
    assert bounds[-1].start == pytest.approx(3.049691492295647)
    assert bounds[-1].end == pytest.approx(10.974386609907096)


@pytest.mark.parametrize("n", [0, 1, -1])
def test_invalid_sample_size(n: int) -> None:
    with pytest.raises(ValueError, match="greater than one"):
        brunk_boyd_hawkins(mean=5.0, stddev=2.0, n=n)


@pytest.mark.parametrize("n", [2.5, 3.0, True, "3"])
def test_non_integer_sample_size(n: object) -> None:
    with pytest.raises(TypeError):
        brunk_boyd_hawkins(mean=5.0, stddev=2.0, n=n)


@pytest.mark.parametrize("stddev", [-1.0, float("inf"), float("-inf"), float("nan")])
def test_invalid_standard_deviation(stddev: float) -> None:
    with pytest.raises(ValueError, match="Standard deviation"):
        brunk_boyd_hawkins(mean=5.0, stddev=stddev, n=5)


@pytest.mark.parametrize("mean", [float("inf"), float("-inf"), float("nan")])
def test_invalid_mean(mean: float) -> None:
    with pytest.raises(ValueError, match="Mean"):
        brunk_boyd_hawkins(mean=mean, stddev=2.0, n=5)


def test_top_level_import() -> None:
    assert callable(brunk_boyd_hawkins)


def test_interior_bounds() -> None:
    mean = 5.0
    stddev = 2.0
    n = 10

    bounds = brunk_boyd_hawkins(mean=mean, stddev=stddev, n=n)

    # Second-smallest observation corresponds to k=n-1
    # in the paper's descending order convention.
    assert bounds[1].start == pytest.approx(mean - stddev * math.sqrt((n - 2) / 2))
    assert bounds[1].end == pytest.approx(mean + stddev / math.sqrt(n - 1))

    # Second-largest observation.
    assert bounds[-2].start == pytest.approx(mean - stddev / math.sqrt(n - 1))
    assert bounds[-2].end == pytest.approx(mean + stddev * math.sqrt((n - 2) / 2))


def test_overflowing_bounds() -> None:
    with pytest.raises((ValueError, OverflowError)):
        brunk_boyd_hawkins(
            mean=1e308,
            stddev=1e308,
            n=30,
        )


@pytest.mark.parametrize(
    ("mean", "stddev"),
    [
        ("invalid", 2.0),
        (5.0, "invalid"),
        (None, 2.0),
        (5.0, None),
    ],
)
def test_non_numeric_inputs(mean: object, stddev: object) -> None:
    with pytest.raises(
        ValueError,
        match="Mean and standard deviation must be finite numbers",
    ):
        brunk_boyd_hawkins(mean=mean, stddev=stddev, n=5)


@pytest.mark.parametrize("n", [3, 5, 10, 30])
def test_all_order_statistic_bounds(n: int) -> None:
    mean = 5.0
    stddev = 2.0

    bounds = brunk_boyd_hawkins(mean=mean, stddev=stddev, n=n)

    for i, bound in enumerate(bounds):
        if i == 0:
            expected = (
                mean - stddev * math.sqrt(n - 1),
                mean - stddev / math.sqrt(n - 1),
            )
        elif i == n - 1:
            expected = (
                mean + stddev / math.sqrt(n - 1),
                mean + stddev * math.sqrt(n - 1),
            )
        else:
            k = n - i
            expected = (
                mean - stddev * math.sqrt((k - 1) / (n - k + 1)),
                mean + stddev * math.sqrt((n - k) / k),
            )

        assert bound.start == pytest.approx(expected[0])
        assert bound.end == pytest.approx(expected[1])
