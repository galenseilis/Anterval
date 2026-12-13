# Anterval

Abstract intervals class.

![](./assets/images/logo.png)

`anterval` provides an `Interval` value object for any ordered type. Each end
can be open or closed, so half-open intervals, open intervals, and degenerate
point intervals are all representable.

## Installation

```console
python3 -m pip install .
```

## Usage

```python
from anterval import Interval

# Half-open [1, 3) by default
interval = Interval(1, 3)

interval.contains(2)   # True
2 in interval          # True
3 in interval          # False

# Choose closedness explicitly
closed = Interval(1, 3, left_closed=True, right_closed=True)
3 in closed            # True

# Degenerate intervals
Interval(5, 5).is_empty()               # True (default is [5, 5))
Interval(5, 5, True, True).is_empty()   # False
```

### Set operations

`intersection()` and `union()` return a new interval, or `None` when the
operation has no single-interval result (the intervals are disjoint, or the
intersection is empty).

```python
from anterval import Interval

a = Interval(1, 4)
b = Interval(3, 6)

a.intersection(b)   # [3, 4)
a.union(b)          # [1, 6)

Interval(1, 2).intersection(Interval(5, 6))  # None
```

### Equality and hashing

Intervals compare and hash by their bounds and closedness, so they work as
dictionary keys and set members.

```python
a = Interval(1, 3)
b = Interval(1, 3)
c = Interval(1, 3, right_closed=True)

a == b          # True
a == c          # False
{Interval(1, 3), Interval(1, 3)}   # one element
```

### Minkowski addition

`+` combines interval bounds element-wise:

```python
Interval(1, 3) + Interval(2, 5)   # [3, 8)
```

## Testing

```console
uv run --group dev pytest
```
