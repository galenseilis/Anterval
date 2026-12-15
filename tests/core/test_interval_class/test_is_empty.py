from anterval import Interval


def test_non_empty_interval() -> None:
    assert not Interval(1, 3).is_empty()


def test_degenerate_point_interval_requires_both_ends_closed() -> None:
    assert not Interval(5, 5, left_closed=True, right_closed=True).is_empty()
    for left_closed, right_closed in [(False, True), (True, False), (False, False)]:
        assert Interval(5, 5, left_closed, right_closed).is_empty()


def test_private_alias_matches_public_method() -> None:
    for interval in (Interval(1, 3), Interval(5, 5)):
        assert interval._is_empty() == interval.is_empty()  # noqa: SLF001
